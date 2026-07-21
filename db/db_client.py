"""
Database Client helper functions for SQLite persistence.
"""
import os
import sqlite3
import json
from typing import List, Dict, Any, Optional

DB_PATH = os.path.join(os.path.dirname(__file__), "incident_db.sqlite")

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    schema_path = os.path.join(os.path.dirname(__file__), "schema.sql")
    with open(schema_path, "r", encoding="utf-8") as f:
        schema_sql = f.read()
    with get_connection() as conn:
        conn.executescript(schema_sql)
        conn.commit()

def save_incident(state_dict: Dict[str, Any]) -> str:
    init_db()
    incident_id = state_dict.get("incident_id")
    if not incident_id:
        return ""

    with get_connection() as conn:
        conn.execute(
            """
            INSERT OR REPLACE INTO incidents (
                incident_id, episode_id, status, failure_mode, root_cause_service,
                blast_radius_services, severity, preliminary_severity, root_cause_narrative,
                prediction_confidence, ttf_seconds, ttf_source, selected_runbook,
                remediation_action, auto_remediated, resolution_status, notified_role,
                notified_name, evidence_json, expert_votes_json, dependency_graph_json
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                incident_id,
                state_dict.get("episode_id", ""),
                state_dict.get("incident_status", "NEW"),
                state_dict.get("predicted_failure_mode", "NONE"),
                state_dict.get("root_cause_service", ""),
                json.dumps(state_dict.get("blast_radius_services", [])),
                state_dict.get("severity", "P4"),
                state_dict.get("preliminary_severity", "P4"),
                state_dict.get("root_cause_narrative", ""),
                state_dict.get("prediction_confidence", 0.0),
                state_dict.get("ttf_seconds"),
                state_dict.get("ttf_source", ""),
                state_dict.get("selected_runbook", ""),
                state_dict.get("remediation_action", ""),
                1 if state_dict.get("auto_remediated") else 0,
                state_dict.get("resolution_status", "PENDING"),
                state_dict.get("notified_role", ""),
                state_dict.get("notified_name", ""),
                json.dumps(state_dict.get("evidence", {})),
                json.dumps(state_dict.get("expert_votes", {})),
                json.dumps(state_dict.get("dependency_graph", {})),
            )
        )
        conn.commit()
    return incident_id

def get_all_incidents() -> List[Dict[str, Any]]:
    init_db()
    with get_connection() as conn:
        cursor = conn.execute("SELECT * FROM incidents ORDER BY created_at DESC")
        rows = cursor.fetchall()
        return [dict(r) for r in rows]

def get_incident_by_id(incident_id: str) -> Optional[Dict[str, Any]]:
    init_db()
    with get_connection() as conn:
        cursor = conn.execute("SELECT * FROM incidents WHERE incident_id = ?", (incident_id,))
        row = cursor.fetchone()
        return dict(row) if row else None

def update_incident_status(incident_id: str, status: str, corrected_mode: Optional[str] = None) -> bool:
    init_db()
    with get_connection() as conn:
        conn.execute("UPDATE incidents SET resolution_status = ? WHERE incident_id = ?", (status, incident_id))
        if corrected_mode:
            conn.execute(
                "INSERT INTO corrections (incident_id, corrected_mode) VALUES (?, ?)",
                (incident_id, corrected_mode)
            )
        conn.commit()
    return True
