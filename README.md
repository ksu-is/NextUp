# NextUp

### A Video Game Backlog Tracker Built with Python

## About the Project

NextUp is a Python program I made to help people organize their video game collections and figure out what to play next.

With games spread across different platforms like Steam, Epic Games, Xbox, and PlayStation, it can be a major pain to remember which games you own, have started, or have finished. The main goal of NextUp is to make managing a growing game backlog easier by keeping everything organized in one place.

## Features

**Game Library:** Add, edit, and remove games from a personal collection and organize them by title, genre, and platform.

**Completion Status:** Mark games as Not Started, Playing, Completed, or Dropped.

**Priority System:** Assign games a Low, Medium, or High priority based on how much you want to play them.

**Search and Filtering:** Search through your library and filter games by status or priority.

**What Should I Play Next? Wheel:** An animated spinning wheel that randomly selects an unfinished game based on preferences such as genre, platform, and priority. (Still my favorite feature)

**Save Progress:** All game information is saved locally using SQLite so it isn't lost when the program closes.

**Offline Functionality:** No accounts, API keys, or internet connection required during normal use.

## Installation

1. Download or clone the NextUp repository.
2. Make sure Python is installed.
3. Open the NextUp folder in a terminal.
4. Install the required library:

   `python -m pip install -r requirements.txt`

5. Launch the application:

   `python main.py`

## Technologies Used

- Python
- PyQt5
- SQLite
- Visual Studio Code
- GitHub

## Project Structure

- `main.py` - Main application and graphical interface
- `database.py` - Saving and loading game information
- `wheel_widget.py` - Animated game selection wheel
- `requirements.txt` - Required external libraries
- `projectroadmap.md` - Development progress and research

## Project Inspiration

I researched two similar projects while developing NextUp:

- [GameTracker](https://github.com/Inderjit01/GameTracker)
- [Siege System](https://github.com/alterpendragon/siege-system)

A speical thanks to these projects they very much helped me understand how graphical interfaces, game libraries, and data storage could be implemented in Python.

## Project Status

**Completed - Sprint 3**

All of the major features I originally planned for NextUp have been implemented. Throughout this project, I learned more about Python, graphical interfaces, databases, GitHub, and troubleshooting errors.

Overall, I'm happy with how NextUp turned out, especially considering this was my first time developing an application like this.

- After a few annoyances it is complete :)