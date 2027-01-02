import sqlite3
from datetime import datetime, timedelta
from pathlib import Path

DB_PATH = Path(__file__).with_name("study.db")

def _get_due_rows():
    with sqlite3.connect(DB_PATH) as db:
        db.execute("PRAGMA foreign_keys = ON")
        rows = db.execute("""
            SELECT t.id, t.name, t.studied_on,
                   COUNT(r.topic_id), MAX(r.reviewed_at),
                   u.id, u.number, s.id, s.name
            FROM topic t
            LEFT JOIN review_event r ON t.id = r.topic_id
            JOIN unit u ON t.unit_id = u.id
            JOIN subject s ON u.subject_id = s.id
            WHERE studied_on IS NOT NULL
            GROUP BY t.id
        """).fetchall()

    today = datetime.now().date()
    dues = []

    for topic_id, name, studied_on, count, last, unit_id, unit_number, subject_id, subject_name in rows:
        times_studied = count + 1
        last = last or studied_on

        if times_studied == 1:
            days = 1
        elif times_studied == 2:
            days = 2
        elif times_studied == 3:
            days = 7
        else:
            days = 16

        last_date = datetime.fromisoformat(last)
        due_date = last_date + timedelta(days=days)

        if due_date.date() <= today:
            dues.append((
                due_date.date(),
                topic_id,
                name,
                unit_id,
                unit_number,
                subject_id,
                subject_name,
            ))

    return dues

def get_due():
    grouped = {}

    for due_date, topic_id, name, unit_id, unit_number, subject_id, subject_name in _get_due_rows():
        subject = grouped.setdefault(subject_id, {
            "name": subject_name,
            "units": {},
        })
        unit = subject["units"].setdefault(unit_id, {
            "number": unit_number,
            "dues": [],
        })
        unit["dues"].append((due_date, name, topic_id))

    return grouped
db = sqlite3.connect("study.db")

def get_subjects():
    with sqlite3.connect(DB_PATH) as db:
            db.execute("PRAGMA foreign_keys = ON")
            rows = db.execute("""
                SELECT id, name FROM subject
            """).fetchall()
            subjects = []
            for row in rows:
                subjects.append((row[0], row[1]))
    return subjects

def mark_revised(topic_id):
    db = sqlite3.connect("study.db")
    db.execute("PRAGMA foreign_keys = ON")
    db.execute("INSERT INTO review_event (topic_id, type) VALUES (?, 'recall')", (topic_id,))
    db.commit()
    db.close()

def mark_revised_unit(unit_id):
    due_topic_ids = [
        topic_id
        for _, topic_id, _, row_unit_id, _, _, _ in _get_due_rows()
        if row_unit_id == unit_id
    ]

    with sqlite3.connect(DB_PATH) as db:
        db.execute("PRAGMA foreign_keys = ON")
        db.executemany(
            "INSERT INTO review_event (topic_id, type) VALUES (?, 'recall')",
            ((topic_id,) for topic_id in due_topic_ids),
        )

    return len(due_topic_ids)

def get_syllabus(subject_id):
    db = sqlite3.connect("study.db")
    units_and_topics = {}
    units = db.execute("SELECT id, number FROM unit WHERE subject_id = ?", (subject_id,)).fetchall()
    for unit in units:
        topics = db.execute("SELECT id, name, studied_on FROM topic WHERE unit_id = ?", (unit[0],))
        units_and_topics[unit[1]] = (topic for topic in topics)
    
    return units_and_topics

def mark_studied(topic_id):
    db = db = sqlite3.connect("study.db")
    db.execute("PRAGMA foreign_keys = ON")
    db.execute("UPDATE topic SET studied_on = ? WHERE id = ?", (datetime.now().date(), topic_id))
    db.commit()
    db.close()