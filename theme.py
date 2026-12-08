FONTS = {
    "ui": "Roboto",
    "title": "Syncopate",
    "mono": "JetBrainsMono Nerd Font",
}

COLORS = {
    "prim": {
        "main": "#1793D1",
        "deep": "#0166a9",
        "high": "#46d6ff",
        "dark": "#022945",
    },
    "bg": {
        "deep": "#1F2335",
        "slate": "#283457",
        "dark": "#071321",
        "term": "#020b1e",
    },
    "fg": {
        "main": "#7898C7",
        "acc": "#ABC9ED",
        "hi": "#85DEFF",
    },
    "ui": {
        "border": "#1793D1",
        "title": "#947CFF",
        "dimmed": "#283457",
        "highlighted": "#46d6ff",
    },
    "status": {
        "success": "#34eb83",
        "error": "#FF4747",
        "warning": "#DAFF1F",
    },
}


def get_stylesheet():
    return """
    /* Main window */
    QMainWindow, QWidget {
        background-color: #020b1e;
        color: #7898C7;
        font-family: "Roboto";
        font-size: 13px;
    }

    /* Header */
    QLabel#appTitle {
        color: #947CFF;
        font-size: 28px;
        font-family: "Syncopate";
        font-weight: bold;
    }

    QLabel#sectionLabel {
        color: #947CFF;
        font-weight: bold;
        font-size: 15px;
    }

    /* Combo box */
    QComboBox {
        background-color: rgba(24, 31, 64, 0.7);
        color: #ABC9ED;
        placeholder-text-color: #283457;
        border: 1px solid rgba(23, 147, 209, 0.3);
        border-radius: 8px;
        padding: 9px 12px;
        min-height: 22px;
    }

    QComboBox:hover {
        border-color: #1793D1;
    }

    QComboBox:focus {
        border-color: #46d6ff;
    }

    QComboBox:on {
        background-color: #020b1e;
        border-color: #1793D1;
    }

    /* Dropdown button */
    QComboBox::drop-down {
        subcontrol-origin: padding;
        subcontrol-position: top right;
        width: 34px;
        background-color: rgba(24, 31, 64, 0.7);
        border-left: 1px solid #1793D1;
        border-top-right-radius: 7px;
        border-bottom-right-radius: 7px;
    }

    QComboBox::drop-down:hover {
        background-color: #182749;
    }

    /* Dropdown arrow */
    QComboBox::down-arrow {
        width: 10px;
        height: 10px;
    }

    /* Dropdown popup */
    QComboBox QAbstractItemView {
        background-color: rgba(24, 31, 64, 0.7);
        color: #ABC9ED;
        border: 1px solid #1793D1;
        selection-background-color: #022945;
        selection-color: #46d6ff;
    }

    /* Dropdown items */
    QComboBox QAbstractItemView::item {
        color: #ABC9ED;
        background-color: rgba(24, 31, 64, 0.7);
        min-height: 24px;
        padding: 8px 12px;
    }

    QComboBox QAbstractItemView::item:hover {
        background-color: #1793D1;
        color: #46d6ff;
    }

    QComboBox QAbstractItemView::item:selected {
        background-color: #022945;
        color: #46d6ff;
    }
    /* Buttons */
    QPushButton {
        background-color: rgba(24, 31, 64, 0.7);
        color: #ABC9ED;
        border: 1px solid rgba(23, 147, 209, 0.3);
        border-radius: 8px;
        padding: 9px 16px;
    }

    QPushButton:hover {
        background-color: #182749;
        border-color: #1793D1;
        color: #00bff4;
    }

    QPushButton:pressed {
        background-color: #022945;
    }

    QPushButton:disabled {
        color: #4A6070;
        background-color: #101827;
        border-color: #283457;
    }

    QPushButton#validateButton {
        background-color: #0166a9;
        color: #FFFFFF;
        border: 1px solid #1793D1;
        font-weight: bold;
        padding: 12px;
    }

    QPushButton#validateButton:hover {
        background-color: #1793D1;
        border-color: #46d6ff;
    }

    /* File list */
    QListWidget {
        background-color: #020b1e;
        border: 1px solid rgba(23, 147, 209, 0.3);
        border-radius: 8px;
        padding: 6px;
        outline: transparent;
    }

    QListWidget::item {
        padding: 9px;
        border-radius: 8px;
    }

    QListWidget::item:hover {
        background-color: #182749;
    }

    QListWidget::item:selected {
        background-color: rgba(24, 31, 64, 0.7);
        border-left: 3px solid #1793D1;
    }

    /* Details panel */
    QPlainTextEdit {
        background-color: #020b1e;
        color: #ABC9ED;
        border: 1px solid #283457;
        border-radius: 8px;
        padding: 10px;
        selection-background-color: #022945;
        selection-color: #46d6ff;
        font-family: "JetBrainsMono Nerd Font";
        font-size: 12px;
    }

    /* Drop area */
    QLabel#dropArea {
        background-color: #020b1e;
        color: #7898C7;
        border: 2px dashed #1793D1;
        border-radius: 8px;
        font-size: 13px;
        padding: 20px;
    }

    /* General labels */
    QLabel#resultLabel {
        color: #46d6ff;
        font-weight: bold;
    }

    QScrollBar:vertical {
        background: #020b1e;
        width: 8px;
        margin: 2px;
    }

    QScrollBar::handle:vertical {
        background: #283457;
        border-radius: 8px;
        min-height: 25px;
    }

    QScrollBar::handle:vertical:hover {
        background: #1793D1;
    }

    QScrollBar::add-line:vertical,
    QScrollBar::sub-line:vertical {
        height: 0px;
    }
    """
