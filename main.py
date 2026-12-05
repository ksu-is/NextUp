
import sys
import random
import sqlite3
from database import load_games, save_games
from wheel_widget import GameWheel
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

# Load previously saved games
try:
    games = load_games()
except sqlite3.Error as error:
    QMessageBox.critical(
        window,
        "Database Error",
        "Unable to load games: " + str(error)
    )
    sys.exit(1)


# Save changes to the database
def update_library(updated_games):
    try:
        save_games(updated_games)
        games[:] = updated_games
        return True

    except sqlite3.Error as error:
        QMessageBox.warning(
            window,
            "Database Error",
            "Unable to save games: " + str(error)
        )
        return False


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

# Create the search and filter controls
filter_widget = QWidget()
filter_layout = QHBoxLayout(filter_widget)
filter_layout.setContentsMargins(0, 0, 0, 0)
filter_layout.setSpacing(10)

# Search bar
search_input = QLineEdit()
search_input.setPlaceholderText("Search your library...")
search_input.setClearButtonEnabled(True)

# Priority filter
priority_filter = QComboBox()
priority_filter.addItems([
    "All Priorities",
    "High",
    "Medium",
    "Low"
])

filter_layout.addWidget(search_input, 1)
filter_layout.addWidget(priority_filter)

content_layout.addWidget(filter_widget)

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

    # Display the game's priority
    priority = QLabel(game["priority"])

    if game["priority"] == "High":
        priority.setObjectName("priorityHigh")
    elif game["priority"] == "Medium":
        priority.setObjectName("priorityMedium")
    else:
        priority.setObjectName("priorityLow")

    # Create the Edit button
    edit_button = QPushButton("Edit")
    edit_button.setObjectName("editGame")
    edit_button.clicked.connect(
        lambda checked: add_game(game)
    )

    # Create the Remove button
    remove_button = QPushButton("Remove")
    remove_button.setObjectName("removeGame")
    remove_button.clicked.connect(
        lambda checked: remove_game(game)
    )

    card_layout.addLayout(game_info)
    card_layout.addStretch()
    card_layout.addWidget(priority)
    card_layout.addWidget(status)
    card_layout.addWidget(edit_button)
    card_layout.addWidget(remove_button)

    return card


# Display games based on the selected page
def change_page(page):
    page_title.setText(page)

    # Remove previously displayed game cards
    while game_layout.count():
        item = game_layout.takeAt(0)

        if item.widget() is not None:
            item.widget().deleteLater()

    # Display the random game selector
    if page == "Play Next":
        page_description.setText("What Should I Play Next?")
        add_game_button.hide()
        filter_widget.hide()

        # Find unfinished games
        eligible_games = []

        for game in games:
            if game["status"] in ["Not Started", "Playing"]:
                eligible_games.append(game)

        # Create the selector interface
        picker = QWidget()
        picker.setObjectName("gameCard")

        picker_layout = QVBoxLayout(picker)
        picker_layout.setContentsMargins(25, 25, 25, 25)
        picker_layout.setSpacing(20)

        picker_title = QLabel("Customize your selection")
        picker_title.setObjectName("pageTitle")

        # Create the genre filter
        genre_filter = QComboBox()
        genre_filter.addItem("All Genres")

        genres = sorted(set(
            game["genre"] for game in eligible_games
        ), key=str.lower)

        genre_filter.addItems(genres)

        # Create the platform filter
        platform_filter = QComboBox()
        platform_filter.addItem("All Platforms")

        platforms = sorted(set(
            game["platform"] for game in eligible_games
        ), key=str.lower)

        platform_filter.addItems(platforms)

        # Create the priority filter
        picker_priority = QComboBox()
        picker_priority.addItems([
            "All Priorities",
            "High",
            "Medium",
            "Low"
        ])

        # Arrange the filters
        picker_filters = QFormLayout()
        picker_filters.setSpacing(10)

        picker_filters.addRow("Genre:", genre_filter)
        picker_filters.addRow("Platform:", platform_filter)
        picker_filters.addRow("Priority:", picker_priority)
        
        # Create the spinning wheel
        wheel = GameWheel()

        # Create the game count and result
        game_count = QLabel()
        game_count.setObjectName("subtitle")

        result = QLabel("Let NextUp choose your next game!")
        result.setObjectName("pickerResult")
        result.setWordWrap(True)

        pick_button = QPushButton("Spin the Wheel")
        pick_button.setObjectName("addGame")

        reset_button = QPushButton("Reset Filters")
        reset_button.setObjectName("editGame")

        # Find games that match the selected filters
        def get_matching_games():
            matching_games = []

            for game in eligible_games:

                if genre_filter.currentIndex() != 0:
                    if game["genre"].lower() != genre_filter.currentText().lower():
                        continue

                if platform_filter.currentIndex() != 0:
                    if game["platform"].lower() != platform_filter.currentText().lower():
                        continue

                if picker_priority.currentIndex() != 0:
                    if game["priority"] != picker_priority.currentText():
                        continue

                matching_games.append(game)

            return matching_games

        # Update the number of eligible games
        def refresh_picker():
            matching_games = get_matching_games()
            
            wheel.set_games(matching_games)

            game_count.setText(
                str(len(matching_games))
                + " eligible games match your filters"
            )

            if matching_games:
                result.setText("Ready to play?")
                pick_button.setEnabled(True)
            else:
                result.setText("No matching games found.")
                pick_button.setEnabled(False)

               # Start the spinning wheel
        def pick_game():
            if not get_matching_games():
                return

            pick_button.setEnabled(False)
            result.setText("Choosing your next game...")

            wheel.spin()

        # Display the selected game
        def show_winner(selected_game):
            result.setText(
                "Your next game is:\n"
                + selected_game["title"] + "\n"
                + selected_game["genre"] + " | "
                + selected_game["platform"] + "\n"
                + selected_game["priority"] + " Priority"
            )

            pick_button.setEnabled(True)

        wheel.finished.connect(show_winner)



        # Reset all filters
        def reset_filters():
            genre_filter.setCurrentIndex(0)
            platform_filter.setCurrentIndex(0)
            picker_priority.setCurrentIndex(0)
            refresh_picker()

        # Connect the buttons and filters
        pick_button.clicked.connect(pick_game)
        reset_button.clicked.connect(reset_filters)

        genre_filter.currentIndexChanged.connect(refresh_picker)
        platform_filter.currentIndexChanged.connect(refresh_picker)
        picker_priority.currentIndexChanged.connect(refresh_picker)

        # Display the selector
        picker_layout.addWidget(picker_title)
        picker_layout.addLayout(picker_filters)
        picker_layout.addWidget(game_count)
        picker_layout.addWidget(wheel)
        picker_layout.addWidget(result)
        picker_layout.addWidget(pick_button)
        picker_layout.addWidget(reset_button)

        game_layout.addWidget(picker)
        game_layout.addStretch()

        refresh_picker()
        return

    add_game_button.show()
    filter_widget.show()

    # Get the current search and priority filter
    search_text = search_input.text().strip().lower()
    selected_priority = priority_filter.currentText()

    visible_games = []

    for game in games:

        # Filter by status
        if page != "My Library" and game["status"] != page:
            continue

        # Filter by priority
        if selected_priority != "All Priorities":
            if game["priority"] != selected_priority:
                continue

        # Search title, genre, and platform
        searchable_text = (
            game["title"] + " " +
            game["genre"] + " " +
            game["platform"]
        ).lower()

        if search_text not in searchable_text:
            continue

        visible_games.append(game)

    page_description.setText(
        str(len(visible_games)) + " games in this category"
    )

    # Display the matching games
    for game in visible_games:
        game_layout.addWidget(create_game_card(game))

    if len(visible_games) == 0:
        empty_message = QLabel("No matching games found")
        empty_message.setObjectName("subtitle")
        game_layout.addWidget(empty_message)

    game_layout.addStretch()

# Open the Add Game window
def add_game(existing_game=None):
    dialog = QDialog(window)
    dialog.setMinimumWidth(400)

    if existing_game is None:
        dialog.setWindowTitle("Add Game")
    else:
        dialog.setWindowTitle("Edit Game")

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

 # Create the priority dropdown
    priority_input = QComboBox()
    priority_input.addItems([
        "Low",
        "Medium",
        "High"
    ])
    priority_input.setCurrentText("Medium")

    # Fill in existing information when editing
    if existing_game is not None:
        title_input.setText(existing_game["title"])
        genre_input.setText(existing_game["genre"])
        platform_input.setText(existing_game["platform"])
        status_input.setCurrentText(existing_game["status"])

    # Add fields to the window
    form_layout.addRow("Game Title:", title_input)
    form_layout.addRow("Genre:", genre_input)
    form_layout.addRow("Platform:", platform_input)
    form_layout.addRow("Status:", status_input)
    form_layout.addRow("Priority:", priority_input)

    # Create confirmation and Cancel buttons
    buttons = QDialogButtonBox(
        QDialogButtonBox.Ok | QDialogButtonBox.Cancel
    )

    if existing_game is None:
        buttons.button(QDialogButtonBox.Ok).setText("Add Game")
    else:
        buttons.button(QDialogButtonBox.Ok).setText("Save Changes")

    form_layout.addRow(buttons)

    # Save the user's game
    def save_game():
        title = title_input.text().strip()
        genre = genre_input.text().strip()
        platform = platform_input.text().strip()
        status = status_input.currentText()
        priority = priority_input.currentText()

        # Make sure all fields are completed
        if not title or not genre or not platform:
            QMessageBox.warning(
                dialog,
                "Missing Information",
                "Please complete all fields."
            )
            return

        game = {
            "title": title,
            "genre": genre,
            "platform": platform,
            "status": status,
            "priority": priority
        }

        # Add a new game or update an existing game
        updated_games = games.copy()

        if existing_game is None:
            updated_games.append(game)
        else:
            for index, saved_game in enumerate(updated_games):
                if saved_game is existing_game:
                    updated_games[index] = game
                    break

        # Save the updated library to the database
        if update_library(updated_games):
            dialog.accept()

    buttons.accepted.connect(save_game)
    buttons.rejected.connect(dialog.reject)

    # Refresh the library
    if dialog.exec_() == QDialog.Accepted:
        if existing_game is None:
            change_page("My Library")
        else:
            change_page(page_title.text())


# Remove a game from the library
def remove_game(game):
    confirmation = QMessageBox.question(
        window,
        "Remove Game",
        "Are you sure you want to remove "
        + game["title"] + "?",
        QMessageBox.Yes | QMessageBox.No,
        QMessageBox.No
    )

    if confirmation == QMessageBox.Yes:
        updated_games = games.copy()

        for index, saved_game in enumerate(updated_games):
            if saved_game is game:
                updated_games.pop(index)
                break

        if update_library(updated_games):
            change_page(page_title.text())


# Connect the Add Game button to the function
add_game_button.clicked.connect(
    lambda checked: add_game()
)

# Refresh the library when search text changes
search_input.textChanged.connect(
    lambda text: change_page(page_title.text())
)

# Refresh the library when priority changes
priority_filter.currentTextChanged.connect(
    lambda text: change_page(page_title.text())
)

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
    
    QPushButton#removeGame {
        background-color: #3c2932;
        color: #ed9696;
        border-radius: 6px;
        padding: 8px 15px;
        text-align: center;
    }

    QPushButton#removeGame:hover {
        background-color: #60343c;
        color: white;
    }
    
       QLabel#priorityHigh {
        color: #f29a9a;
        font-weight: bold;
        padding: 5px;
    }

    QLabel#priorityMedium {
        color: #e5c17b;
        font-weight: bold;
        padding: 5px;
    }

    QLabel#priorityLow {
        color: #8acba7;
        font-weight: bold;
        padding: 5px;
    }

        QLabel#pickerResult {
        color: #a6a2ff;
        font-size: 24px;
        font-weight: bold;
        background-color: #20232d;
        border-radius: 8px;
        padding: 20px;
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