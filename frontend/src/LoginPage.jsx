import { useState } from "react";
import { useNavigate } from "react-router-dom";

export default function LoginPage() {

  const [email, setEmail] =
    useState("");

  const [password, setPassword] =
    useState("");

  const navigate =
    useNavigate();

  const handleLogin = () => {

    if (!email || !password) {

      alert(
        "Please enter email and password"
      );

      return;
    }

    localStorage.setItem(
      "user",
      email
    );

    navigate("/dashboard");
  };

  return (

    <div
      style={{
        minHeight: "100vh",
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        background:
          "linear-gradient(135deg,#0f172a,#1e293b)"
      }}
    >

      <div
        style={{
          width: "400px",
          padding: "30px",
          borderRadius: "20px",
          background:
            "rgba(255,255,255,.08)"
        }}
      >

        <h1>
          HackMatch AI
        </h1>

        <br />

        <input
          type="email"
          placeholder="Email"
          value={email}
          onChange={(e)=>
            setEmail(
              e.target.value
            )
          }
          style={{
            width:"100%",
            padding:"12px",
            marginBottom:"15px"
          }}
        />

        <input
          type="password"
          placeholder="Password"
          value={password}
          onChange={(e)=>
            setPassword(
              e.target.value
            )
          }
          style={{
            width:"100%",
            padding:"12px"
          }}
        />

        <br />
        <br />

        <button
          onClick={handleLogin}
          style={{
            width:"100%",
            padding:"12px"
          }}
        >
          Login
        </button>

      </div>

    </div>

  );
}