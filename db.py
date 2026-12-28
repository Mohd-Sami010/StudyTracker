import sqlite3

db = sqlite3.connect("study.db")

query = """
INSERT INTO topic (name, unit_id) VALUES ("Problem classes", "202_1")
"""
db.execute(query)
db.commit()