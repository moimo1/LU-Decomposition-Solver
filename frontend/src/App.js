import { useState } from "react";
import "./App.css";

function App() {
  const [equations, setEquations] = useState("");
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const compute = async () => {
    // Clear previous results
    setResult(null);
    setError(null);

    // Prepare payload
    const equationsList = equations
      .split("\n")
      .map((line) => line.trim())
      .filter((line) => line !== "");

    if (equationsList.length === 0) {
      setError("Please enter at least one equation.");
      return;
    }

    try {
      const res = await fetch("http://127.0.0.1:5000/solve", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ equations: equationsList }),
      });

      const data = await res.json();

      if (!res.ok) {
        setError(data.error || "An error occurred.");
      } else {
        setResult(data);
      }
    } catch (err) {
      setError("Could not connect to Flask backend.");
    }
  };

  return (
    <div className="container">
      <header>
        <h1>LU Decomposition Solver</h1>
        <p>Enter your system of linear equations below.</p>
      </header>

      <div className="input-section">
        <textarea
          rows={6}
          placeholder={`Example:
2x + 3y - z = 5
4x - y + 5z = 6
-2x + 7y + 2z = 3`}
          value={equations}
          onChange={(e) => setEquations(e.target.value)}
        />
        <br />
        <button className="compute-btn" onClick={compute}>
          Solve System
        </button>
      </div>

      {error && <div className="error-msg">{error}</div>}

      {result && (
        <div className="results-container">
          
          {/* Summary Section */}
          <div className="summary-box">
            <h3>Variables Found: {result.variables.join(", ")}</h3>
            <div className="final-answer">
              <h4>Solution Vector x:</h4>
              <pre>{JSON.stringify(result.x, null, 2)}</pre>
            </div>
          </div>

          {/* Matrices Section */}
          <div className="matrix-grid">
            <div className="matrix-card">
              <h4>L Matrix (Lower)</h4>
              <pre>{JSON.stringify(result.L, null, 2)}</pre>
            </div>
            <div className="matrix-card">
              <h4>U Matrix (Upper)</h4>
              <pre>{JSON.stringify(result.U, null, 2)}</pre>
            </div>
          </div>

          {/* Simulation Log Section */}
          <div className="simulation-section">
            <h3>🧮 Step-by-Step Calculation Log</h3>
            <div className="console-log">
              {result.steps.map((step, idx) => (
                <div 
                  key={idx} 
                  className={step.startsWith("---") ? "log-header" : "log-entry"}
                >
                  {step}
                </div>
              ))}
            </div>
          </div>

        </div>
      )}
    </div>
  );
}

export default App;