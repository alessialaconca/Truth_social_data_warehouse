import csv
import pyodbc
from pathlib import Path

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=131.114.50.57;"
    "DATABASE=Group_ID_14_DB;"
    "UID=Group_ID_14;"
    "PWD=04AIXZEG;"
    "TrustServerCertificate=yes;"
)
cursor = conn.cursor()
cursor.fast_executemany = True

BASE_DIR = Path.home() / "Documents" / "GitHub" / "Lab_DS" / "punto_4_corretto"


def to_int(val):
    return None if val == "" else int(float(val))


def to_float(val):
    return None if val == "" else float(val)


def to_str(val):
    return None if val == "" else val


def to_bool(val):
    if val == "":
        return None
    return val == "True"


def to_time_int(val):
    return None if val == "" else int(val.replace(":", ""))


def read_csv(filename, converters):
    rows = []
    with open(filename, encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        next(reader)  # Skip header
        for row in reader:
            rows.append([conv(cell) for conv, cell in zip(converters, row)])
    return rows


# DELETE EXISTING ROWS
tables_to_clear = [
    "dbo.TruthMedia_python",
    "dbo.TruthHashtag_python",
    "dbo.Events_python",
    "dbo.Truths_python",
    "dbo.Hashtags_python",
    "dbo.Users_python",
    "dbo.Media_python",
    "dbo.EventDates_python",
]

for table in tables_to_clear:
    cursor.execute(f"DELETE FROM {table}") # per ogni tabella,, si esegue una query per cancellarne il contenuto

# EventDates
rows = read_csv(
    BASE_DIR / "EventDates.csv",
    [to_int, to_int, to_int, to_int, to_str, to_int],
)
cursor.setinputsizes([
    (pyodbc.SQL_INTEGER, 0, 0),
    (pyodbc.SQL_INTEGER, 0, 0),
    (pyodbc.SQL_TINYINT, 0, 0),
    (pyodbc.SQL_TINYINT, 0, 0),
    (pyodbc.SQL_WVARCHAR, 20, 0),
    (pyodbc.SQL_SMALLINT, 0, 0),
])
cursor.executemany(
    "INSERT INTO dbo.EventDates_python (DateId, MonthId, EventDay, EventMonth, EventSeason, EventYear) "
    "VALUES (?, ?, ?, ?, ?, ?)",
    rows,
)


# Users
rows = read_csv(BASE_DIR / "users.csv", [to_int, to_str, to_int])
cursor.setinputsizes([
    (pyodbc.SQL_INTEGER, 0, 0),
    (pyodbc.SQL_WVARCHAR, 255, 0),
    (pyodbc.SQL_INTEGER, 0, 0),
])
cursor.executemany(
    "INSERT INTO dbo.Users_python (UserId, Username, FollowerCount) "
    "VALUES (?, ?, ?)",
    rows,
)

# Truths
rows = read_csv(
    BASE_DIR / "truths.csv",
    [to_int, to_bool, to_bool, to_int, to_int, to_str, to_float, to_int, to_str],
)
# TruthId, IsRetruth, IsReply, TruthRetruthed, Category, OriginalTruth
rows = [[r[0], r[1], r[2], r[4], r[8], r[7]] for r in rows]

cursor.setinputsizes([
    (pyodbc.SQL_BIGINT, 0, 0),
    (pyodbc.SQL_BIT, 0, 0),
    (pyodbc.SQL_BIT, 0, 0),
    (pyodbc.SQL_BIGINT, 0, 0),
    (pyodbc.SQL_WVARCHAR, 100, 0),
    (pyodbc.SQL_BIGINT, 0, 0),
])
cursor.executemany(
    "INSERT INTO dbo.Truths_python "
    "(TruthId, IsRetruth, IsReply, TruthRetruthed, Category, OriginalTruth) "
    "VALUES (?, ?, ?, ?, ?, ?)",
    rows,
)

# Events
rows = read_csv(
    BASE_DIR / "events.csv",
    [to_int, to_str, to_int, to_int, to_int, to_time_int, to_int, to_str, to_float],
)
cursor.setinputsizes([
    (pyodbc.SQL_INTEGER, 0, 0),
    (pyodbc.SQL_VARCHAR, 3, 0),
    (pyodbc.SQL_BIGINT, 0, 0),
    (pyodbc.SQL_INTEGER, 0, 0),
    (pyodbc.SQL_INTEGER, 0, 0),
    (pyodbc.SQL_INTEGER, 0, 0),
    (pyodbc.SQL_INTEGER, 0, 0),
    (pyodbc.SQL_WVARCHAR, 512, 0),
    (pyodbc.SQL_FLOAT, 0, 0),

])
cursor.executemany(
    "INSERT INTO dbo.Events_python "
    "(EventId, EventType, TruthId, UserId, DateId, EventDateTimeET, AuthorId, Hashtag, MediaSizeMB) "
    "VALUES (?, ?, ?, ?, ?, ?, ?)",
    rows,
)


conn.commit()
cursor.close()
conn.close()