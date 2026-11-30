
import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QHBoxLayout, QVBoxLayout, QLabel, QPushButton,
    QScrollArea, QDialog, QFormLayout, QLineEdit,
    QComboBox, QDialogButtonBox, QMessageBox
)

# Start the application
app = QApplication(sys.argv)

window = QMainWindow()
window.setWindowTitle("NextUp")
window.resize(1100, 700)

# Create the main layout
central_widget = QWidget()
window.setCentralWidget(central_widget)

main_layout = QHBoxLayout(central_widget)
main_layout.setContentsMargins(0, 0, 0, 0)
main_layout.setSpacing(0)

# Create the sidebar
sidebar = QWidget()
sidebar.setFixedWidth(220)
sidebar.setObjectName("sidebar")

sidebar_layout = QVBoxLayout(sidebar)
sidebar_layout.setContentsMargins(15, 20, 15, 20)
sidebar_layout.setSpacing(10)

# NextUp logo and subtitle
logo = QLabel("NextUp")
logo.setObjectName("logo")

subtitle = QLabel("BACKLOG TRACKER")
subtitle.setObjectName("subtitle")

sidebar_layout.addWidget(logo)
sidebar_layout.addWidget(subtitle)
sidebar_layout.addSpacing(20)

# Create the main content area
# Stored games entered by the user
games = []

# Create the main content area
content = QWidget()
content_layout = QVBoxLayout(content)
content_layout.setContentsMargins(30, 30, 30, 30)
content_layout.setSpacing(15)

# Create the library header
header_layout = QHBoxLayout()

page_title = QLabel("My Library")
page_title.setObjectName("pageTitle")

add_game_button = QPushButton("+ Add Game")
add_game_button.setObjectName("addGame")

header_layout.addWidget(page_title)
header_layout.addStretch()
header_layout.addWidget(add_game_button)

content_layout.addLayout(header_layout)

# Library description
page_description = QLabel()
page_description.setObjectName("subtitle")
content_layout.addWidget(page_description)

# Create a scrollable game library
scroll_area = QScrollArea()
scroll_area.setWidgetResizable(True)

game_container = QWidget()
game_layout = QVBoxLayout(game_container)
game_layout.setContentsMargins(0, 0, 0, 0)
game_layout.setSpacing(10)

scroll_area.setWidget(game_container)
content_layout.addWidget(scroll_area)

# Create an individual game card
def create_game_card(game):
    card = QWidget()
    card.setObjectName("gameCard")

    card_layout = QHBoxLayout(card)
    card_layout.setContentsMargins(18, 15, 18, 15)

    game_info = QVBoxLayout()

    title = QLabel(game["title"])
    title.setObjectName("gameTitle")

    details = QLabel(
        game["genre"] + " | " + game["platform"]
    )
    details.setObjectName("subtitle")

    game_info.addWidget(title)
    game_info.addWidget(details)

    status = QLabel(game["status"])
    status.setObjectName("gameStatus")

    card_layout.addLayout(game_info)
    card_layout.addStretch()
    card_layout.addWidget(status)

    return card

# Display games based on the selected page
def change_page(page):
    page_title.setText(page)

    # Remove previously displayed game cards
    while game_layout.count():
        item = game_layout.takeAt(0)

        if item.widget() is not None:
            item.widget().deleteLater()

    # Play Next will be implemented in Sprint 3
    if page == "Play Next":
        page_description.setText("Coming in Sprint 3")
        add_game_button.hide()
        game_layout.addStretch()
        return

    add_game_button.show()

    # Filter the game library
    visible_games = []

    for game in games:
        if page == "My Library" or game["status"] == page:
            visible_games.append(game)

    page_description.setText(
        str(len(visible_games)) + " games in this category"
    )

    # Display the selected games
    for game in visible_games:
        game_layout.addWidget(create_game_card(game))

    if len(visible_games) == 0:
        empty_message = QLabel("No games in this category")
        empty_message.setObjectName("subtitle")
        game_layout.addWidget(empty_message)

    game_layout.addStretch()

# Open the Add Game window
def add_game():
    dialog = QDialog(window)
    dialog.setWindowTitle("Add Game")
    dialog.setMinimumWidth(400)

    form_layout = QFormLayout(dialog)
    form_layout.setContentsMargins(25, 25, 25, 25)
    form_layout.setSpacing(15)

    # Create input fields
    title_input = QLineEdit()
    title_input.setPlaceholderText("Enter game title")

    genre_input = QLineEdit()
    genre_input.setPlaceholderText("Enter genre")

    platform_input = QLineEdit()
    platform_input.setPlaceholderText("Enter platform")

    # Create the status dropdown
    status_input = QComboBox()
    status_input.addItems([
        "Not Started",
        "Playing",
        "Completed",
        "Dropped"
    ])

    # Add the fields to the window
    form_layout.addRow("Game Title:", title_input)
    form_layout.addRow("Genre:", genre_input)
    form_layout.addRow("Platform:", platform_input)
    form_layout.addRow("Status:", status_input)

    # Create Add Game and Cancel buttons
    buttons = QDialogButtonBox(
        QDialogButtonBox.Ok | QDialogButtonBox.Cancel
    )

    buttons.button(QDialogButtonBox.Ok).setText("Add Game")

    form_layout.addRow(buttons)

    # Save the user's game
    def save_game():
        title = title_input.text().strip()
        genre = genre_input.text().strip()
        platform = platform_input.text().strip()
        status = status_input.currentText()

        # Make sure all fields are completed
        if not title or not genre or not platform:
            QMessageBox.warning(
                dialog,
                "Missing Information",
                "Please complete all fields."
            )
            return

        # Create a new game dictionary
        game = {
            "title": title,
            "genre": genre,
            "platform": platform,
            "status": status
        }

        games.append(game)

        dialog.accept()

    buttons.accepted.connect(save_game)
    buttons.rejected.connect(dialog.reject)

    # Refresh the library after adding a game
    if dialog.exec_() == QDialog.Accepted:
        change_page("My Library")


# Connect the Add Game button to the function
add_game_button.clicked.connect(add_game)

# Display the library when NextUp launches
change_page("My Library")

# Create navigation buttons
pages = [
    "My Library",
    "Not Started",
    "Playing",
    "Completed",
    "Dropped"
]

for page in pages:
    button = QPushButton(page)
    button.clicked.connect(
        lambda checked, name=page: change_page(name)
    )
    sidebar_layout.addWidget(button)

# Push the Play Next button to the bottom
sidebar_layout.addStretch()

play_next = QPushButton("Play Next")
play_next.setObjectName("playNext")
play_next.clicked.connect(
    lambda: change_page("Play Next")
)

sidebar_layout.addWidget(play_next)

# Combine the sidebar and content area
main_layout.addWidget(sidebar)
main_layout.addWidget(content)

# Style the application
window.setStyleSheet("""
    QWidget {
        background-color: #15171e;
        color: #f0f1f5;
        font-family: Segoe UI;
        font-size: 14px;
    }

    QWidget#sidebar {
        background-color: #20232d;
    }

    QLabel {
        background-color: transparent;
    }

    QLabel#logo {
        color: #a6a2ff;
        font-size: 32px;
        font-weight: bold;
    }

    QLabel#subtitle {
        color: #9ca3af;
        font-size: 12px;
    }

    QLabel#pageTitle {
        font-size: 28px;
        font-weight: bold;
    }

    QWidget#gameCard {
        background-color: #242630;
        border-radius: 8px;
    }

    QLabel#gameTitle {
        font-size: 17px;
        font-weight: bold;
    }

    QLabel#gameStatus {
        color: #a6a2ff;
        font-size: 13px;
        font-weight: bold;
    }

    QScrollArea {
        border: none;
        background-color: #15171e;
    }

    QPushButton#addGame {
        background-color: #7771dc;
        color: white;
        font-weight: bold;
        padding: 12px 20px;
        text-align: center;
    }

    QPushButton#addGame:hover {
        background-color: #8983ed;
    }

    QPushButton#addGame:disabled {
        background-color: #555178;
        color: #dddddd;
    }
    QPushButton {
        background-color: transparent;
        color: #b4b8c6;
        border: none;
        border-radius: 6px;
        padding: 12px;
        text-align: left;
    }

    QPushButton:hover {
        background-color: #37354f;
        color: #ffffff;
    }
    QLineEdit, QComboBox {
        background-color: #242630;
        color: #f0f1f5;
        border: 1px solid #393d49;
        border-radius: 6px;
        padding: 10px;
        min-height: 20px;
    }

    QLineEdit:focus, QComboBox:focus {
        border: 1px solid #a6a2ff;
    }

    QComboBox QAbstractItemView {
        background-color: #242630;
        color: #f0f1f5;
        selection-background-color: #7771dc;
    }

    QDialog QPushButton {
        background-color: #7771dc;
        color: white;
        border-radius: 6px;
        padding: 10px 18px;
        font-weight: bold;
        text-align: center;
    }

    QDialog QPushButton:hover {
        background-color: #8983ed;
    }
    
    QPushButton#playNext {
        background-color: #7771dc;
        color: white;
        font-weight: bold;
        text-align: center;
    }

    QPushButton#playNext:hover {
        background-color: #8983ed;
    }
""")

# Display the application
window.show()

sys.exit(app.exec_())