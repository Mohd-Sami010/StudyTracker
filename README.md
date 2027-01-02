# Study Tracker

A local study planner that tells you which topics to revise today. It is built with Python, FastAPI and SQLite, and keeps all data on your own machine.

## Features

- Organise study material as subjects, units and topics
- Mark a topic as studied, then get reminded to revise it
- See due topics, most overdue first
- Record a revision with one click
- Browse each subject's syllabus

## Revision schedule

The next revision date depends on how often a topic has been covered, counted from the last time.

| Times covered (first study included) | Next revision after |
|---|---|
| 1 | 1 day |
| 2 | 3 days |
| 3 | 7 days |
| 4 or more | 16 days |

## Tech stack

- **Backend:** FastAPI, served by Uvicorn
- **Database:** SQLite (`sqlite3`)
- **Templates:** Jinja2

## Database design

| Table | Stores |
|---|---|
| `subject` | Subject code, name and semester |
| `unit` | Units within a subject |
| `topic` | Topics within a unit, and the date first studied |
| `review_event` | One row per revision, with its type, time and optional score |
| `material` | Study files (planned, not yet used) |

A subject has many units, a unit has many topics and a topic has many review events.

## Setup

```bash
pip install fastapi uvicorn jinja2
python setup.py
```

**Warning:** `setup.py` drops and recreates the tables, so running it again deletes your data.

Add subjects, units and topics from the terminal menu:

```bash
python tracker.py
```

Then start the web app:

```bash
uvicorn web:app
```

Open http://127.0.0.1:8000. On Windows, you can use a `start.bat` file to launch it.

## Planned

- Upload and view study material
- Add subjects and topics from the web page
- A recall prediction model