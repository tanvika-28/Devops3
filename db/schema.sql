-- Operational Incident Persistence Schema
CREATE TABLE IF NOT EXISTS incidents (
    incident_id           TEXT PRIMARY KEY,
    episode_id            TEXT,
    status                TEXT,
    failure_mode          TEXT,
    root_cause_service    TEXT,
    blast_radius_services TEXT,
    severity              TEXT,
    preliminary_severity  TEXT,
    root_cause_narrative  TEXT,
    prediction_confidence REAL,
    ttf_seconds           REAL,
    ttf_source            TEXT,
    selected_runbook      TEXT,
    remediation_action    TEXT,
    auto_remediated       INTEGER DEFAULT 0,
    resolution_status     TEXT,
    notified_role         TEXT,
    notified_name         TEXT,
    evidence_json         TEXT,
    expert_votes_json     TEXT,
    dependency_graph_json TEXT,
    created_at            REAL DEFAULT (strftime('%s','now'))
);

-- Offline Learning & Model Retraining Schema
CREATE TABLE IF NOT EXISTS corrections (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    incident_id     TEXT,
    original_mode   TEXT,
    corrected_mode  TEXT,
    corrected_by    TEXT,
    corrected_at    REAL DEFAULT (strftime('%s','now'))
);

CREATE TABLE IF NOT EXISTS weibull_history (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    failure_mode    TEXT,
    mtbf_hours      REAL,
    mttr_hours      REAL,
    recorded_at     REAL DEFAULT (strftime('%s','now'))
);
