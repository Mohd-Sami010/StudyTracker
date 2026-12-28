import sqlite3
from datetime import datetime, timedelta
from pathlib import Path

DB_PATH = Path(__file__).with_name("study.db")

def get_due():
    # with sqlite3.connect(DB_PATH) as db:
    db.execute("PRAGMA foreign_keys = ON")
    rows = db.execute("""
        SELECT t.name, t.studied_on, COUNT(r.topic_id), MAX(r.reviewed_at)
        FROM topic t
        LEFT JOIN review_event r ON t.id = r.topic_id
        WHERE studied_on IS NOT NULL
        GROUP BY t.id
    """).fetchall()

    today = datetime.now().date()
    dues = []

    for name, studied_on, count, last in rows:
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
        print(due_date.date())

        if due_date.date() <= today:
            dues.append((due_date, name))

    return dues
db = sqlite3.connect("study.db")
def add_review():
    for row in db.execute("SELECT id, name FROM topic WHERE studied_on IS NOT NULL"):
        print(row[0], row[1])

    topic_id = int(input("Enter topic: "))
    kind = input("Type (recall/quiz/test/explain): ")
    text = input("Score 0-100 (Enter to skip): ")
    score = float(text) if text else None

    db.execute(
        "INSERT INTO review_event (topic_id, type, score) VALUES (?, ?, ?)",
        (topic_id, kind, score),
    )
    db.commit()

def mark_studied():
    for row in db.execute("SELECT id, name FROM topic WHERE studied_on IS NULL"):
        print(row[0], row[1])
    topic_id = int(input("Topic you studied: "))
    db.execute("UPDATE topic SET studied_on = date('now', 'localtime') WHERE id = ?", (topic_id,))
    db.commit()

def add_subject():
    subject_id = int(input("Enter subject id: "))
    subject_name = input("Enter subject name: ")
    subject_semester = int(input("Enter semester: "))
    db.execute("INSERT INTO subject VALUES (?, ?, ?)", (subject_id, subject_name, subject_semester))
    db.commit()

    print("All subjects:")
    for row in db.execute("SELECT * FROM subject"):
        print(row[0], row[1], row[2])

def add_unit():
    unit_number = int(input("Enter unit number: "))
    print("All Subject:")
    for row in db.execute("SELECT * FROM subject"):
        print(row[0], row[1], row[2])
    subject_id = int(input("Enter subject id: "))
    unit_id = str(subject_id) + "_" + str(unit_number)

    db.execute("INSERT INTO unit VALUES (?, ?, ?)", (unit_id, subject_id, unit_number))
    db.commit()

def add_topic(topic_name, unit_id):
    db.execute("INSERT INTO topic (name, unit_id) VALUES (?, ?)", (topic_name, unit_id))
    db.commit()

def add_topics():
    subject_id = input("Enter subject id: ")
    unit_number = input("Enter Unit number: ")

    unit_id = subject_id + "_" + unit_number
    topic_names = input("Enter comma separated topic names: ")

    for topic_name in topic_names.split(","):
        topic_name = topic_name.strip()
        if topic_name: add_topic(topic_name, unit_id)

# db.execute("DELETE FROM topic")
# db.commit()
while True:
    choice = input("\n1. Due today\n2. Add review\n3. Mark studied\n4. Add subject\n5. Add unit\n6. Add topics\n7. Query\nq. Quit\nEnter choice: ")
    if choice == "1":
        get_due()
    elif choice == "2":
        add_review()
    elif choice == "3":
        mark_studied()
    elif choice == "4":
        add_subject()
    elif choice == "5":
        add_unit()
    elif choice == "6":
        add_topics()
    elif choice == "7":
        db.execute(input("Enter query: "))
        db.commit()
    elif choice == "q":
        break

db.commit()