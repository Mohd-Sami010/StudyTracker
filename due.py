import sqlite3
from datetime import datetime, timedelta

db = sqlite3.connect("study.db")
db.execute("PRAGMA foreign_keys = ON")

query = """
SELECT t.name, COUNT(r.topic_id), MAX(r.reviewed_at)
FROM topic t LEFT JOIN review_event r ON t.id = r.topic_id
GROUP BY t.id
"""

for name, count, last in db.execute(query):
    if count == 0:
        print(name, "- due now")
        continue
    if count == 1:
        days = 1
    elif count == 2:
        days = 2
    else:
        days = 7

    last_date = datetime.fromisoformat(last)
    due_date = last_date + timedelta(days=days)

    print(name, "due on", due_date.date())