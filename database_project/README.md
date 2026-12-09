# Expense Tracker (Database Version, Project 3)

# Project Requirements:

Project must use a multi-module, multi-tier application architecture
Project must use a industry-standard structure (See Chapter 9)
Project must use pipenv and a virtual environment. (See Chapter 10)
Project must use a build.sh file to consolidate complex commands. (See Chapter 11)
Project must use Object-Oriented Programming. (See Chapters 17 & 18) 
Project must read database connection settings from a YAML configuration file. (See PyYAML on pypi.org)
Use MAMP or MAMP PRO for your MySQL Database. (See Chapter 22)
Project must supply bash scripts to drop and create the database. (See Chapters 23 & 24)

# Expense Tracker (Database Version)

A console app for entering, filtering, and exporting expense reports. Expenses can be saved to a JSON file, a MySQL database, or both.

## Setup

Required: Python 3, pipenv, and MAMP with MySQL running on port 3306. Database settings go in "config/app_config.yaml".

## How To Run

Run these from the project root in Git Bash:

    ./build.sh --install
    ./build.sh --initialize_database
    ./build.sh --runmain

Run `./build.sh` with no arguments to see all options.

## Menu Options

Add Expense Report: Enter expenses then choose to save to a file, the database, or both.
Filter Expense Reports: Filter database expenses by date range and/or category.
Export Report to CSV: Export a report's expenses from the database to a CSV file for Excel.
Open Expense Report: Open a saved JSON report file.
Quit: Quits.