CREATE TABLE IF NOT EXISTS candidates(

id INTEGER PRIMARY KEY AUTOINCREMENT,

name TEXT,

email TEXT,

phone TEXT,

skills TEXT,

role TEXT,

ats_score INTEGER,

filename TEXT,

upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);