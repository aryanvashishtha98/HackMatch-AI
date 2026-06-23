import { useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "./api";

export default function RegisterPage() {

  const navigate = useNavigate();

  const [formData, setFormData] = useState({
    name: "",
    skills: "",
    experience: "",
    interests: "",
    preferred_role: ""
  });

  const handleSubmit = async () => {

    try {

      const response = await api.post(
        "/register",
        formData
      );

      // Authentication Session
      localStorage.setItem(
        "user",
        formData.name
      );

      alert(
        "Participant Registered Successfully!\n\nID: " +
        response.data.id
      );

      navigate("/dashboard");

    } catch (err) {

      console.log(err);

      alert(
        "Registration Failed"
      );

    }

  };

  return (

    <div className="container">

      <div className="glass">

        <h1>
          Participant Registration
        </h1>

        <br />

        <input
          placeholder="Name"
          value={formData.name}
          onChange={(e) =>
            setFormData({
              ...formData,
              name: e.target.value
            })
          }
        />

        <input
          placeholder="Skills"
          value={formData.skills}
          onChange={(e) =>
            setFormData({
              ...formData,
              skills: e.target.value
            })
          }
        />

        <input
          placeholder="Experience"
          value={formData.experience}
          onChange={(e) =>
            setFormData({
              ...formData,
              experience: e.target.value
            })
          }
        />

        <input
          placeholder="Interests"
          value={formData.interests}
          onChange={(e) =>
            setFormData({
              ...formData,
              interests: e.target.value
            })
          }
        />

        <input
          placeholder="Preferred Role"
          value={formData.preferred_role}
          onChange={(e) =>
            setFormData({
              ...formData,
              preferred_role:
                e.target.value
            })
          }
        />

        <br />

        <button
          onClick={handleSubmit}
        >
          Register Participant
        </button>

      </div>

    </div>

  );
}