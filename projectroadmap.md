# NextUp Project Roadmap

**(Solo Dev Being Jack Davison)**

## Sprint 1: Setup and Research

- [x] Create the NextUp repository in KSU-IS
- [x] Create the NextUp GitHub team
- [x] Become the team Maintainer
- [x] Connect the team to the repository
- [x] Finish and commit README.md
- [x] Find and review a similar Python project
- [x] Attempt to run the existing project's code
- [x] Document what worked, what didn't, and what I learned
- [x] Create and commit projectroadmap.md
- [x] Complete the Sprint 1 Review and Log

## Sprint 2: Building the Basics
**est timeline** Nov 30th, 2026 

- [x] Create the main Python file for NextUp
- [x] Install PyQt5 and successfully launch the application
- [x] Create a graphical navigation sidebar
- [x] Design the game library interface
- [x] Create an Add Game window
- [x] Allow users to manually enter a game's title, genre, and platform
- [x] Implement game statuses (Not Started, Playing, Completed, Dropped)
- [x] Allow users to update game information
- [x] Create a function to remove games from the library
- [x] Implement a SQLite database to save and load games
- [x] Test all basic functionality and fix errors
- [x] Complete at least six meaningful GitHub commits
- [x] Complete the Sprint 2 Review and Log

## Future Features

**Due: December 4, 2026**

<<<<<<< HEAD
- [x] Make priority system (Low, Medium, High)
- [x] Search and filter their library
=======
- [ ] make priority system (Low, Medium, High)
- [ ] Search and filter their library
>>>>>>> 74b7872139c7dcc8ea27525272bdebf1d3df293f
- [ ] Create the "What Should I Play Next?" random selector
- [ ] Add genre, platform, and priority filters to the random selector
- [ ] Turn the random selector into a spinning wheel
- [ ] Improve the graphical interface and visual styling
- [ ] Test all functionality and fix errors
- [ ] Finalize README and installation instructions
- [ ] Complete the Sprint 3 Review and Log

## Researching Similar Projects

### Siege System
https://github.com/alterpendragon/siege-system

What I learned:

After looking through Siege System, I got a better idea of how a game backlog tracker could work using Python. It has a fairly simplistic interface which I would like to incorporate into NextUp, at least for the earlier versions. One major difference is that Siege System uses an external API to retrieve game information, while I plan on letting users manually enter their games instead.

How I attempted to run it:

I downloaded Siege System from GitHub then opened using VSC. After installing the required packages, I ran main.py through the terminal. The program started successfully, and I was able to navigate to the main menu, which included options for viewing, filtering, adding, deleting, and updating games.

Problems I encountered:

The main issue I encountered was when I tried adding a game to the backlog. Every time I entered a game title, the program displayed an "Error fetching game data" message. After looking into it, I found that the program wanted a RAWG API key to retrieve game information, which I hadn't configured. Since I don't plan on using APIs for NextUp, I decided not to spend additional time setting one up. Instead, I'll focus on building a system where users can manually enter and manage their own games.
### GameTracker
https://github.com/Inderjit01/GameTracker

I also found this project and plan to look at its
backlog management features for inspiration.
