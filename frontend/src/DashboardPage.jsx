import { useState, useEffect } from "react";
import api from "./api";

export default function DashboardPage() {
  const [participantCount, setParticipantCount] = useState(0);
  const [teams, setTeams] = useState([]);
  const [loading, setLoading] = useState(false);
  const [generating, setGenerating] = useState(false);
  const [error, setError] = useState("");
  const [theme, setTheme] = useState("");

  useEffect(() => {
    loadDashboard();
  }, []);

  const loadDashboard = async () => {
    setLoading(true);
    setError("");
    try {
      const participantsRes = await api.get("/participants");
      const teamsRes = await api.get("/teams");
      const summaries = teamsRes.data.teams || [];

      // Each summary only has 4 fields — fetch full detail per team
      // (members, assigned roles, project idea, judge verdict).
      const detailed = await Promise.all(
        summaries.map(async (t) => {
          try {
            const detail = await api.get(`/team/${t.id}`);
            return {
              ...t,
              members: detail.data.members || [],
              project: detail.data.project,
              judge: parseJudge(detail.data.judge),
            };
          } catch {
            return { ...t, members: [], project: null, judge: null };
          }
        })
      );

      setParticipantCount(participantsRes.data.participants?.length || 0);
      setTeams(detailed);
    } catch (err) {
      console.log(err);
      setError("Could not reach the backend. Is Flask running on port 5000?");
    } finally {
      setLoading(false);
    }
  };

  const handleGenerateTeams = async () => {
    setGenerating(true);
    setError("");
    try {
      await api.post("/generate-teams", { theme });
      await loadDashboard();
    } catch (err) {
      console.log(err);
      setError("Team generation failed. Check the backend terminal.");
    } finally {
      setGenerating(false);
    }
  };

  const avgWinProb = teams.length
    ? Math.round(
        teams.reduce((sum, t) => sum + (t.winning_probability || 0), 0) / teams.length
      )
    : 0;

  return (
    <div className="container">
      <h1 className="title">🚀 HackMatch AI</h1>
      <p className="subtitle">Autonomous Team Formation Engine</p>

      {error && (
        <div
          style={{
            background: "rgba(255,80,80,.12)",
            border: "1px solid rgba(255,80,80,.3)",
            padding: "12px",
            borderRadius: "10px",
            marginBottom: "20px",
            textAlign: "center",
          }}
        >
          {error}
        </div>
      )}

      <div className="stats-container">
        <div className="stat-card">
          <h2>{participantCount}</h2>
          <p>Participants</p>
        </div>
        <div className="stat-card">
          <h2>{teams.length}</h2>
          <p>Teams Generated</p>
        </div>
        <div className="stat-card">
          <h2>{avgWinProb}%</h2>
          <p>Avg. Winning Chance</p>
        </div>
      </div>

      <div className="glass" style={{ marginTop: "30px" }}>
        <h3>Hackathon Theme</h3>
        <input
          type="text"
          placeholder="Example: AI for Healthcare"
          value={theme}
          onChange={(e) => setTheme(e.target.value)}
          style={{ width: "100%", padding: "12px", borderRadius: "10px", marginBottom: "15px" }}
        />
        <button onClick={handleGenerateTeams} disabled={generating} style={{ width: "100%" }}>
          {generating ? "Running 7 AI Agents..." : "Generate Teams"}
        </button>
      </div>

      <br />

      {loading ? (
        <p style={{ textAlign: "center" }}>Loading...</p>
      ) : teams.length === 0 ? (
        <div className="glass" style={{ textAlign: "center" }}>
          <p>No teams yet. Register at least 4 participants, then click Generate Teams.</p>
        </div>
      ) : (
        teams.map((team) => (
          <div key={team.id} className="glass" style={{ marginBottom: "30px" }}>
            <h2>{team.team_name}</h2>

            <p>Chemistry: {team.chemistry_score}% &nbsp;·&nbsp; Compatibility: {team.compatibility_score}%</p>
            <p style={{ fontSize: "28px", fontWeight: "bold", color: "#00ff88" }}>
              Winning Probability: {team.winning_probability}%
            </p>

            <h3>👥 Team Members & Roles</h3>
            {team.members.length === 0 ? (
              <p>No member data available.</p>
            ) : (
              <ul>
                {team.members.map((m) => (
                  <li key={m.id}>
                    <strong>{m.name}</strong> — {m.assigned_role || "Team Member"} (Skills: {m.skills})
                  </li>
                ))}
              </ul>
            )}

            <h3>🚀 Recommended Project</h3>
            {team.project ? (
              <div style={{ background: "rgba(255,255,255,.05)", padding: "15px", borderRadius: "12px" }}>
                <h4>{team.project.title}</h4>
                <p>{team.project.description}</p>
                <p>
                  Innovation: {team.project.innovation_score}% &nbsp;·&nbsp;
                  Feasibility: {team.project.feasibility_score}%
                </p>
              </div>
            ) : (
              <p>No project recommendation available.</p>
            )}

            <h3>🏆 AI Judge Verdict</h3>
            {team.judge ? (
              <>
                <p><strong>Strengths:</strong></p>
                <ul>
                  {team.judge.strengths.map((s, i) => <li key={i}>{s}</li>)}
                </ul>
                <p><strong>Weaknesses:</strong></p>
                <ul>
                  {team.judge.weaknesses.map((w, i) => <li key={i}>{w}</li>)}
                </ul>
                <p><strong>Recommendations:</strong></p>
                <ul>
                  {team.judge.recommendations.map((r, i) => <li key={i}>{r}</li>)}
                </ul>
              </>
            ) : (
              <p>No judge data available.</p>
            )}
          </div>
        ))
      )}
    </div>
  );
}

// judge_results stores strengths/weaknesses/recommendations as JSON
// text in SQLite — parse them back into real arrays for rendering.
function parseJudge(judge) {
  if (!judge) return null;
  const safeParse = (val) => {
    try {
      const parsed = JSON.parse(val);
      return Array.isArray(parsed) ? parsed : [];
    } catch {
      return [];
    }
  };
  return {
    winning_probability: judge.winning_probability,
    strengths: safeParse(judge.strengths),
    weaknesses: safeParse(judge.weaknesses),
    recommendations: safeParse(judge.recommendations),
  };
}