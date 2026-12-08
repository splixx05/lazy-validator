import sys
from pathlib import Path

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QColor, QIcon, QPalette
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QPlainTextEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from theme import get_stylesheet
from updater import check_for_updates
from validator import validate_xml

BASE_DIR = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
LOGO_PATH = BASE_DIR / "assets" / "logo.png"


class DropArea(QLabel):
    files_dropped = Signal(list)

    def __init__(self):
        super().__init__("Drop XML files here\n\nor select files below")
        self.setObjectName("dropArea")
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setMinimumHeight(130)
        self.setAcceptDrops(True)

        self.setStyleSheet(get_stylesheet())

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()

    def dropEvent(self, event):
        files = [
            url.toLocalFile()
            for url in event.mimeData().urls()
            if url.isLocalFile() and url.toLocalFile().lower().endswith(".xml")
        ]

        if files:
            self.files_dropped.emit(files)

        event.acceptProposedAction()


class LazyValidator(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Lazy Validator")
        self.setMinimumSize(600, 600)
        self.setWindowIcon(QIcon(str(LOGO_PATH)))

        self.setup_ui()
        self._update_checker = check_for_updates(self)
        self.setStyleSheet(get_stylesheet())

        palette = self.schema_selector.palette()
        palette.setColor(QPalette.ColorRole.PlaceholderText, QColor("#283457"))

        self.schema_selector.setPalette(palette)

    def setup_ui(self):
        # Main container
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(30, 25, 30, 25)
        main_layout.setSpacing(20)

        # Header
        header_layout = QHBoxLayout()

        logo = QLabel()
        logo.setPixmap(QIcon(str(LOGO_PATH)).pixmap(78, 78))

        title = QLabel("Lazy Validator")
        title.setObjectName("appTitle")

        header_layout.addWidget(logo)
        header_layout.addWidget(title)
        header_layout.addStretch()

        main_layout.addLayout(header_layout)

        # Schema selection
        self.schema_selector = QComboBox()
        self.schema_selector.setPlaceholderText("-- Select a Schema --")

        self.schema_selector.addItems(
            [
                "camt.053 V04",
                "camt.053 V08",
                "pain.001 V09",
            ]
        )

        self.schema_selector.setCurrentIndex(-1)

        main_layout.addWidget(self.schema_selector)

        # Drop area
        self.drop_area = DropArea()
        self.drop_area.files_dropped.connect(self.add_files)

        main_layout.addWidget(self.drop_area)

        # File selection
        self.select_button = QPushButton("Select XML Files")
        self.select_button.clicked.connect(self.select_files)

        main_layout.addWidget(self.select_button)

        # File queue
        self.file_list = QListWidget()
        self.file_list.setMinimumHeight(120)
        self.file_list.currentItemChanged.connect(self.show_file_details)
        main_layout.addWidget(self.file_list)

        # Queue controls
        queue_layout = QHBoxLayout()

        self.remove_button = QPushButton("Remove Selected")
        self.remove_button.clicked.connect(self.remove_selected)

        self.clear_button = QPushButton("Clear Queue")
        self.clear_button.clicked.connect(self.clear_queue)

        queue_layout.addWidget(self.remove_button)
        queue_layout.addWidget(self.clear_button)
        queue_layout.addStretch()

        main_layout.addLayout(queue_layout)

        # Validation
        self.validate_button = QPushButton("Validate XML")
        self.validate_button.setObjectName("validateButton")
        self.validate_button.setEnabled(False)
        self.validate_button.clicked.connect(self.validate_files)

        main_layout.addWidget(self.validate_button)

        # Validation details
        details_label = QLabel("Validation Details")
        details_label.setObjectName("sectionLabel")

        self.details_view = QPlainTextEdit()
        self.details_view.setReadOnly(True)
        self.details_view.setPlaceholderText(
            "Select a file to see its validation details..."
        )
        self.details_view.setMinimumHeight(120)

        main_layout.addWidget(details_label)
        main_layout.addWidget(self.details_view)

    def select_files(self):
        files, _ = QFileDialog.getOpenFileNames(
            self, "Select XML Files", str(Path.home()), "XML Files (*.xml)"
        )

        if files:
            self.add_files(files)

    def add_files(self, files):
        existing = {
            self.file_list.item(i).data(Qt.ItemDataRole.UserRole)
            for i in range(self.file_list.count())
        }

        for file in files:
            path = str(Path(file).resolve())

            if path not in existing:
                item = QListWidgetItem(Path(path).name)
                item.setData(Qt.ItemDataRole.UserRole, path)
                item.setToolTip(path)

                self.file_list.addItem(item)
                existing.add(path)

        self.update_queue()

    def remove_selected(self):
        for item in self.file_list.selectedItems():
            self.file_list.takeItem(self.file_list.row(item))

        self.update_queue()

    def clear_queue(self):
        self.file_list.clear()
        self.update_queue()

    def update_queue(self):
        count = self.file_list.count()

        self.validate_button.setEnabled(count > 0)

    def validate_files(self):
        schema_name = self.schema_selector.currentText()

        valid_count = 0
        invalid_count = 0

        for i in range(self.file_list.count()):
            item = self.file_list.item(i)
            file_path = Path(item.data(Qt.ItemDataRole.UserRole))

            try:
                validate_xml(file_path, schema_name)

                item.setText(f"✓  {file_path.name}")
                item.setForeground(QColor("#7bd88f"))

                item.setData(
                    Qt.ItemDataRole.UserRole + 1,
                    "No validation errors.\n\nThis XML matches the selected schema.",
                )

                valid_count += 1

            except Exception as error:
                item.setText(f"✗  {file_path.name}")
                item.setForeground(QColor("#ff6b6b"))

                item.setData(
                    Qt.ItemDataRole.UserRole + 1, self.format_validation_error(error)
                )

                invalid_count += 1

        self.show_file_details(self.file_list.currentItem(), None)

    def format_validation_error(self, error):
        error_log = getattr(error, "error_log", None)

        if not error_log:
            return f"{type(error).__name__}\n\n{error}"

        messages = []

        for entry in error_log:
            location = []

            if entry.line:
                location.append(f"Line {entry.line}")

            if entry.column:
                location.append(f"Column {entry.column}")

            location_text = ", ".join(location)

            messages.append(f"{entry.level_name} — {location_text}\n{entry.message}")

        return "\n\n".join(messages)

    def show_file_details(self, current, previous):
        if current is None:
            self.details_view.clear()
            return

        details = current.data(Qt.ItemDataRole.UserRole + 1)

        self.details_view.setPlainText(
            details or "This file has not been validated yet."
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Use Qt's own widget rendering instead of native macOS controls
    app.setStyle("Fusion")

    window = LazyValidator()
    window.show()

    sys.exit(app.exec())
