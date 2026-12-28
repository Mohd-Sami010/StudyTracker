import sqlite3

db = sqlite3.connect("study.db")
db.execute("PRAGMA foreign_keys = ON")

for row in db.execute("SELECT id, name FROM topic"):
    print(row[0], row[1])

topic_id = int(input("Enter topic: "))
rating = int(input("Enter how much you remember (1-4): "))

db.execute("INSERT INTO review_event (topic_id, type, rating) VALUES (? , 'recall', ?)", (topic_id, rating))

db.commit()

for row in db.execute("SELECT * FROM review_event"):
    print(row)