import sqlite3

db = sqlite3.connect("study.db")
db.execute("PRAGMA foreign_keys = ON")

db.executescript("""
DROP TABLE IF EXISTS review_event;
DROP TABLE IF EXISTS material;
DROP TABLE IF EXISTS topic;
DROP TABLE IF EXISTS unit;
DROP TABLE IF EXISTS subject;

PRAGMA foreign_keys = ON;

CREATE TABLE subject (
    id INT NOT NULL PRIMARY KEY CHECK (id BETWEEN 100 AND 999),
    name TEXT NOT NULL,
    semester INTEGER NOT NULL
);

CREATE TABLE unit (
    id TEXT NOT NULL PRIMARY KEY,
    subject_id INTEGER NOT NULL REFERENCES subject(id),
    number INTEGER NOT NULL CHECK (number BETWEEN 1 AND 9),
    CHECK (id = subject_id || '_' || number)
);

CREATE TABLE topic (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    unit_id TEXT NOT NULL REFERENCES unit(id)
);

CREATE TABLE material (
    id INTEGER PRIMARY KEY,
    type TEXT NOT NULL
        CHECK (type IN ('pdf', 'video', 'markdown', 'image', 'slides')),
    title TEXT NOT NULL,
    file_path TEXT NOT NULL,
    subject_id INTEGER NOT NULL REFERENCES subject(id)
);

CREATE TABLE review_event (
    id INTEGER PRIMARY KEY,
    topic_id INTEGER NOT NULL REFERENCES topic(id),
    type TEXT NOT NULL
        CHECK (type IN ('recall', 'quiz', 'test', 'explain')),
    reviewed_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime')),
    rating INTEGER NOT NULL CHECK (rating BETWEEN 1 AND 4),
    score REAL,
    duration_minutes INTEGER
);

INSERT INTO subject VALUES (202, 'Theory of Computation', 4);
INSERT INTO unit VALUES ('202_1', 202, 1);
INSERT INTO topic (name, unit_id) VALUES ('Introduction', '202_1'), ('Alphabets', '202_1');
INSERT INTO review_event (topic_id, type, rating) VALUES (2, 'recall', 3);
""")

db.commit()
print("Tables created")