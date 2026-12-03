from enum import Enum
from PySide6.QtCore import Qt, QModelIndex, Signal, QPointF
from PySide6.QtGui import (
    QStandardItemModel, QStandardItem, QColor, QBrush,
    QIcon, QPixmap, QPainter, QPolygonF
)
from PySide6.QtWidgets import QMenu, QTreeView
import json


class TaskStatus(Enum):
    NOT_TESTED = 0
    PASSED = 1
    FAILED = 2
    SKIPPED = 3


STATUS_LABELS = {
    TaskStatus.NOT_TESTED: "Не перевірено",
    TaskStatus.PASSED: "Перевірено",
    TaskStatus.FAILED: "Провалено",
    TaskStatus.SKIPPED: "Пропущено",
}

STATUS_COLORS = {
    TaskStatus.NOT_TESTED: None,
    TaskStatus.PASSED: QColor("#2ecc71"),
    TaskStatus.FAILED: QColor("#e74c3c"),
    TaskStatus.SKIPPED: QColor("#f39c12"),
}

ID_ROLE = Qt.UserRole + 1
NETS_ROLE = Qt.UserRole + 2
MODE_ROLE = Qt.UserRole + 3
STATUS_ROLE = Qt.UserRole + 4
DESCRIPTION_ROLE = Qt.UserRole + 5
OPTIONS_ROLE = Qt.UserRole + 6
KIND_ROLE = Qt.UserRole + 7
TESTING_ROLE = Qt.UserRole + 8
CURRENT_ROLE = Qt.UserRole + 9  # NEW: чи є цей рядок "поточним кроком" раннера
TITLE_ROLE = Qt.UserRole + 10       # оригінальна назва кроку (без візуальних маркерів типу брейкпоінта)
BREAKPOINT_ROLE = Qt.UserRole + 11  # чи стоїть на кроці брейкпоінт (візуальний стан, джерело правди — runner)

# статус <-> ключ в options
STATUS_TO_OPTION_KEY = {
    TaskStatus.PASSED: "pass",
    TaskStatus.FAILED: "fail",
    TaskStatus.SKIPPED: "skip",
}

# Підсвітка поточного кроку — аналог жовтої стрілки на рядку в дебагері IDE.
# Значення за замовчуванням; під тему їх міняє TaskListModel.apply_palette().
CURRENT_STEP_BACKGROUND = QColor("#3a3f5c")
CURRENT_STEP_MARKER_COLOR = QColor("#f1c40f")

BREAKPOINT_PREFIX = "⛔ "  # текстовий маркер брейкпоінта в назві кроку (гутер тут не передбачений)


def _make_current_step_icon(color: QColor = CURRENT_STEP_MARKER_COLOR) -> QIcon:
    """Іконка-трикутник 'сюди дійшов раннер', малюється один раз і кешується."""
    pixmap = QPixmap(14, 14)
    pixmap.fill(Qt.transparent)
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.Antialiasing)
    painter.setBrush(QBrush(color))
    painter.setPen(Qt.NoPen)
    triangle = QPolygonF([QPointF(2, 2), QPointF(12, 7), QPointF(2, 12)])
    painter.drawPolygon(triangle)
    painter.end()
    return QIcon(pixmap)


class TaskListModel(QStandardItemModel):
    # Сигнал: текст для записи в лог (без таймштампа — это забота View)
    logRequested = Signal(str)
    # NEW: id кроку, який щойно став поточним ("" якщо маркер знято)
    currentStepChanged = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setHorizontalHeaderLabels(["Назва", "Тип перевірки", "Статус"])
        self.scenario_name = ""
        self.start_id = None
        self._current_id = None
        self._current_icon = _make_current_step_icon()
        self._status_colors = dict(STATUS_COLORS)
        self._current_background = QColor(CURRENT_STEP_BACKGROUND)

    def apply_palette(self, status_colors: dict, current_background: QColor,
                      current_marker: QColor):
        """
        Кольори під тему інтерфейсу: {TaskStatus: QColor|None}, фон і маркер
        поточного кроку. Перефарбовує вже показані рядки.
        """
        self._status_colors = dict(status_colors)
        self._current_background = QColor(current_background)
        self._current_icon = _make_current_step_icon(current_marker)

        for row in range(self.rowCount()):
            self._paint_status(row, self.get_status(self.index(row, 0)))

        if self._current_id is not None:
            index = self.get_index_by_id(self._current_id)
            if index is not None:
                self.item(index.row(), 0).setIcon(self._current_icon)
                self._paint_row_background(index.row(), self._current_background)

    def _paint_row_background(self, row: int, color: QColor | None):
        """Фон усього рядка (усі колонки) — None прибирає підсвітку."""
        for column in range(self.columnCount()):
            item = self.item(row, column)
            if item is None:
                continue
            if color is None:
                item.setData(None, Qt.BackgroundRole)
            else:
                item.setBackground(QBrush(color))

    def _paint_status(self, row: int, status: "TaskStatus"):
        status_item = self.item(row, 2)
        color = self._status_colors.get(status)
        if color is not None:
            status_item.setForeground(QBrush(color))
        else:
            status_item.setData(None, Qt.ForegroundRole)

    def load_from_file(self, path: str):
        with open(path, encoding="utf-8") as f:
            data = json.load(f)

        self.removeRows(0, self.rowCount())
        self.scenario_name = data.get("name", "")
        self.start_id = data.get("start")
        self._current_id = None  # старий id більше не відповідає жодному рядку

        for step in data["steps"]:
            general = step.get("general", {})
            testing = step.get("testing", {})
            options = step.get("options", {})
            nets = step.get("nets", [])
            kind = testing.get("kind")

            step_id = general.get("id")
            title = general.get("title", step_id)
            description = general.get("description", "-")
            mode = testing.get("mode", "manual")

            name_item = QStandardItem(title)
            name_item.setEditable(False)
            name_item.setData(step_id, ID_ROLE)
            name_item.setData(nets, NETS_ROLE)
            name_item.setData(mode, MODE_ROLE)
            name_item.setData(TaskStatus.NOT_TESTED.value, STATUS_ROLE)
            name_item.setData(description, DESCRIPTION_ROLE)
            name_item.setData(options, OPTIONS_ROLE)
            name_item.setData(kind, KIND_ROLE)
            name_item.setData(testing, TESTING_ROLE)
            name_item.setData(False, CURRENT_ROLE)
            name_item.setData(title, TITLE_ROLE)
            name_item.setData(False, BREAKPOINT_ROLE)

            mode_labels = {"manual": "Ручний", "auto": "Автоматичний", "info": "Інформація"}
            type_item = QStandardItem(mode_labels.get(mode, mode))
            type_item.setEditable(False)

            status_item = QStandardItem(STATUS_LABELS[TaskStatus.NOT_TESTED])
            status_item.setEditable(False)

            self.appendRow([name_item, type_item, status_item])

    # ---- Геттеры ----

    def get_id(self, index: QModelIndex) -> str:
        return self.item(index.row(), 0).data(ID_ROLE)

    def get_title(self, index: QModelIndex) -> str:
        """Людяне ім'я кроку (для логів) — з TITLE_ROLE, а не item.text(),
        бо item.text() може містити візуальний префікс брейкпоінта."""
        item = self.item(index.row(), 0)
        return item.data(TITLE_ROLE) or item.text()

    def get_nets(self, index: QModelIndex) -> list:
        return self.item(index.row(), 0).data(NETS_ROLE) or []

    def get_mode(self, index: QModelIndex) -> str:
        return self.item(index.row(), 0).data(MODE_ROLE)

    def get_description(self, index: QModelIndex) -> str:
        return self.item(index.row(), 0).data(DESCRIPTION_ROLE) or "-"

    def get_options(self, index: QModelIndex) -> dict:
        return self.item(index.row(), 0).data(OPTIONS_ROLE) or {}

    def get_status(self, index: QModelIndex) -> TaskStatus:
        return TaskStatus(self.item(index.row(), 0).data(STATUS_ROLE))

    def get_hint(self, index: QModelIndex) -> str:
        """Хинт по текущему (последнему установленному) результату шага."""
        status = self.get_status(index)
        key = STATUS_TO_OPTION_KEY.get(status)
        if key is None:
            return "-"
        return self.get_options(index).get(key, {}).get("hint", "-")

    def get_kind(self, index: QModelIndex) -> str | None:
        return self.item(index.row(), 0).data(KIND_ROLE)

    def get_testing(self, index: QModelIndex) -> dict:
        return self.item(index.row(), 0).data(TESTING_ROLE) or {}

    def get_index_by_id(self, step_id: str) -> QModelIndex | None:
        for row in range(self.rowCount()):
            index = self.index(row, 0)
            if self.get_id(index) == step_id:
                return index
        return None

    def get_current_id(self) -> str | None:
        return self._current_id

    def is_current(self, index: QModelIndex) -> bool:
        return bool(self.item(index.row(), 0).data(CURRENT_ROLE))

    def set_status_by_id(self, step_id: str, status: TaskStatus):
        index = self.get_index_by_id(step_id)
        if index is None:
            print(f"Крок '{step_id}' не знайдено")
            return
        self.set_status(index, status)

    def set_status(self, index: QModelIndex, status: TaskStatus):
        row = index.row()
        name_item = self.item(row, 0)
        status_item = self.item(row, 2)

        name_item.setData(status.value, STATUS_ROLE)
        status_item.setText(STATUS_LABELS[status])

        self._paint_status(row, status)

        # Логирование результата по options[pass/fail].log
        key = STATUS_TO_OPTION_KEY.get(status)
        if key is not None:
            log_text = self.get_options(index).get(key, {}).get("log")
            if log_text:
                self.logRequested.emit(log_text)

    # ---- Поточний крок (маркер дебагера, як стрілка на рядку в IDE) ----

    def set_current(self, index: QModelIndex | None):
        """
        Позначає рядок як 'поточний крок' раннера. Знімає позначку з
        попереднього поточного рядка (якщо був). index=None — просто
        прибрати маркер (дебаг зупинено/скинуто).
        """
        if self._current_id is not None:
            prev_index = self.get_index_by_id(self._current_id)
            if prev_index is not None:
                prev_item = self.item(prev_index.row(), 0)
                prev_item.setData(False, CURRENT_ROLE)
                prev_item.setIcon(QIcon())
                self._paint_row_background(prev_index.row(), None)

        if index is None:
            self._current_id = None
            self.currentStepChanged.emit("")
            return

        item = self.item(index.row(), 0)
        item.setData(True, CURRENT_ROLE)
        item.setIcon(self._current_icon)
        self._paint_row_background(index.row(), self._current_background)

        self._current_id = self.get_id(index)
        self.currentStepChanged.emit(self._current_id)

    def clear_current(self):
        self.set_current(None)

    def reset_statuses(self):
        """Скидає статуси всіх кроків до NOT_TESTED — для Restart дебагу."""
        for row in range(self.rowCount()):
            index = self.index(row, 0)
            self.set_status(index, TaskStatus.NOT_TESTED)

    # ---- Брейкпоінти (лише візуальне відображення; джерело правди — runner) ----

    def set_breakpoint_marker(self, step_id: str, enabled: bool):
        """Викликається у відповідь на runner.breakpointsChanged. Сам по собі
        нічого не вирішує щодо зупинки дебагу — це суто позначка в дереві."""
        index = self.get_index_by_id(step_id)
        if index is None:
            return
        item = self.item(index.row(), 0)
        item.setData(enabled, BREAKPOINT_ROLE)
        original_title = item.data(TITLE_ROLE) or item.text()
        item.setText((BREAKPOINT_PREFIX + original_title) if enabled else original_title)

    def is_breakpoint_marker(self, index: QModelIndex) -> bool:
        return bool(self.item(index.row(), 0).data(BREAKPOINT_ROLE))

    # ---- Прогрес сценарію (для індикатора в статус-барі) ----

    def get_status_counts(self) -> dict:
        """{'total': N, TaskStatus.PASSED: n, TaskStatus.FAILED: n, ...} —
        для лічильника "Пройдено X/Y, помилок: Z" у статус-барі."""
        counts = {status: 0 for status in TaskStatus}
        for row in range(self.rowCount()):
            counts[self.get_status(self.index(row, 0))] += 1
        counts["total"] = self.rowCount()
        return counts