CREATE TABLE IF NOT EXISTS participants (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    skills TEXT,
    experience TEXT,
    interests TEXT,
    preferred_role TEXT,
    personality_answers TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS skill_analysis (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    participant_id INTEGER,
    strengths TEXT,
    weaknesses TEXT,
    recommended_role TEXT,
    confidence INTEGER,
    FOREIGN KEY (participant_id) REFERENCES participants(id)
);

CREATE TABLE IF NOT EXISTS personality_analysis (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    participant_id INTEGER,
    personality_type TEXT,
    confidence INTEGER,
    FOREIGN KEY (participant_id) REFERENCES participants(id)
);

CREATE TABLE IF NOT EXISTS teams (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    team_name TEXT,
    chemistry_score INTEGER,
    compatibility_score INTEGER,
    winning_probability INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS team_members (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    team_id INTEGER,
    participant_id INTEGER,
    assigned_role TEXT,
    FOREIGN KEY (team_id) REFERENCES teams(id),
    FOREIGN KEY (participant_id) REFERENCES participants(id)
);

CREATE TABLE IF NOT EXISTS project_recommendations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    team_id INTEGER,
    title TEXT,
    description TEXT,
    innovation_score INTEGER,
    feasibility_score INTEGER,
    FOREIGN KEY (team_id) REFERENCES teams(id)
);

CREATE TABLE IF NOT EXISTS judge_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    team_id INTEGER,
    winning_probability INTEGER,
    strengths TEXT,
    weaknesses TEXT,
    recommendations TEXT,
    FOREIGN KEY (team_id) REFERENCES teams(id)
);