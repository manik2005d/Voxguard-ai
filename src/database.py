
import sqlite3
import json
from pathlib import Path

# Store database inside the project's data folder
DB_PATH = Path(__file__).resolve().parent.parent / "data" / "voxguard.db"


def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS audit_reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversation_id TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            status TEXT NOT NULL,
            risk_score INTEGER NOT NULL,
            risk_level TEXT NOT NULL,
            total_unique_violations INTEGER NOT NULL,
            report_json TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def save_audit(report):
    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        INSERT INTO audit_reports (
            conversation_id,
            timestamp,
            status,
            risk_score,
            risk_level,
            total_unique_violations,
            report_json
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        report["conversation_id"],
        report["timestamp"],
        report["status"],
        report["risk_score"],
        report["risk_level"],
        report["total_unique_violations"],
        json.dumps(report)
    ))

    conn.commit()
    conn.close()


def get_audit_history():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    rows = conn.execute("""
        SELECT report_json
        FROM audit_reports
        ORDER BY id ASC
    """).fetchall()

    conn.close()

    return [
        json.loads(row["report_json"])
        for row in rows
    ]
