import { Link } from "react-router-dom";

export default function LandingPage() {
  return (
    <div className="container">

      <h1 className="title">
        HackMatch AI
      </h1>

      <p className="subtitle">
        Autonomous Team Formation Engine
      </p>

      <p style={{
        marginTop:"20px",
        fontSize:"20px"
      }}>
        Build Better Teams. Win Better Hackathons.
      </p>

      <Link to="/register">
        <button
          style={{
            width:"250px"
          }}
        >
          Get Started
        </button>
      </Link>
      <Link to="/dashboard">
  <button>
    Dashboard
  </button>
</Link>

    </div>
  );
}
