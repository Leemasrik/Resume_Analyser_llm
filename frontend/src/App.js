import { useState } from "react";
import "./App.css";

function SkillChip({ text, type }) {
  return (
    <span className={`chip ${type}`}>
      {text}
    </span>
  );
}

export default function App() {
  const [resume, setResume] = useState(null);
  const [job, setJob] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!resume || !job) {
      alert("Please upload resume and enter job description");
      return;
    }

    const formData = new FormData();
    formData.append("resume", resume);
    formData.append("job", job);

    setLoading(true);
    setResult(null);

    try {
      const response = await fetch("http://127.0.0.1:5000/analyze", {
        method: "POST",
        body: formData,
      });

      const text = await response.text();

      try {
        const data = JSON.parse(text);
        setResult(data);
      } catch (err) {
        console.error("Response was not JSON:", text);
        setResult({ analysis: text });
      }
    } catch (error) {
      console.error(error);
      alert("Error connecting to backend");
    }

    setLoading(false);
  };

  return (
    <div className="page">
      <div className="card">

        <h1 className="title">AI Resume Analyzer</h1>

        {/* Upload + JD Input */}
        <form onSubmit={handleSubmit} className="form">
          <div className="input-block">
            <label className="label">Upload Resume (PDF)</label>
            <input
              type="file"
              accept="application/pdf"
              onChange={(e) => setResume(e.target.files[0])}
              className="file-input"
            />
            {resume && <p className="file-name">{resume.name}</p>}
          </div>

          <div className="input-block">
            <label className="label">Paste Job Description</label>
            <textarea
              className="textarea"
              rows="6"
              value={job}
              onChange={(e) => setJob(e.target.value)}
            ></textarea>
          </div>

          <button className="btn" type="submit" disabled={loading}>
            {loading ? "Analyzing..." : "Analyze Resume"}
          </button>
        </form>

        {/* Loading */}
        {loading && <p className="loading">Analyzing... Please wait</p>}

        {/* Result Section */}
        {result && !loading && (
          <div className="result-section">

            {/* Match Percentage */}
            {result.match_percentage !== undefined && (
              <div className="progress-box">
                <p className="section-title">Match Percentage</p>

                <div className="progress-bar">
                  <div
                    className="progress-fill"
                    style={{ width: `${result.match_percentage}%` }}
                  ></div>
                </div>

                <p className="progress-text">{result.match_percentage}% match</p>
              </div>
            )}

            {/* Matched Skills */}
            {result.matched_skills && (
              <div>
                <p className="section-title">Matched Skills</p>
                <div className="chip-box">
                  {result.matched_skills.map((s, i) => (
                    <SkillChip
                      key={i}
                      text={Array.isArray(s) ? s[0] : s}
                      type="chip-match"
                    />
                  ))}
                </div>
              </div>
            )}

            {/* Missing Skills */}
            {result.missing_skills && (
              <div>
                <p className="section-title">Missing Skills</p>
                <div className="chip-box">
                  {result.missing_skills.map((s, i) => (
                    <SkillChip
                      key={i}
                      text={Array.isArray(s) ? s[0] : s}
                      type="chip-miss"
                    />
                  ))}
                </div>
              </div>
            )}

            {/* AI Suggestions */}
            <div style={{ marginTop: "20px" }}>
              <p className="section-title">AI Suggestions</p>
              <pre className="analysis-box">{result.analysis}</pre>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
