import React, { useState, useEffect, useRef } from "react";
import ReactDOM from "react-dom";
import "./App.css";
import ResumeForm, { DEFAULT_ROLES } from "./components/ResumeForm";
import Result from "./components/Result";

const API_BASE_URL = process.env.REACT_APP_API_URL || (
  typeof window !== "undefined" && window.location.port === "3000"
    ? "http://127.0.0.1:8000/api"
    : "/api"
);

// Generates and stores a unique persistent ID for this specific browser / device
const getOrCreateDeviceId = () => {
  try {
    let id = localStorage.getItem("resumeiq_device_id");
    if (!id) {
      id = "dev_" + Math.random().toString(36).substring(2, 12) + "_" + Date.now().toString(36);
      localStorage.setItem("resumeiq_device_id", id);
    }
    return id;
  } catch (e) {
    return "dev_default";
  }
};

function App() {
  const resultRef = useRef(null);
  const historyRef = useRef(null);
  const [file, setFile] = useState(null);
  const [jobType, setJobType] = useState("");
  const [roleName, setRoleName] = useState("");
  const [jobDescription, setJobDescription] = useState("");
  const [availableRoles, setAvailableRoles] = useState(DEFAULT_ROLES);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [history, setHistory] = useState([]);
  const [showHistory, setShowHistory] = useState(false);
  const [showConfirmModal, setShowConfirmModal] = useState(false);
  // eslint-disable-next-line no-unused-vars
  const [aiStats, setAiStats] = useState({
    total_skills_known: 100,
    auto_learned_skills_count: 0,
    total_resumes_analyzed: 0,
    total_jds_learned: 0
  });

  const fetchAIStats = async () => {
    try {
      const res = await fetch(`${API_BASE_URL}/ai-stats/`);
      if (res.ok) {
        const data = await res.json();
        setAiStats(data);
      }
    } catch (err) {
      console.warn("Could not fetch AI stats:", err);
    }
  };

  const fetchRoles = async () => {
    try {
      const res = await fetch(`${API_BASE_URL}/roles/`);
      if (res.ok) {
        const data = await res.json();
        if (data && data.IT) {
          setAvailableRoles(data);
        }
      }
    } catch (err) {
      console.warn("Could not fetch roles from backend, using defaults:", err);
    }
  };

  const fetchHistory = async () => {
    try {
      const deviceId = getOrCreateDeviceId();
      const res = await fetch(`${API_BASE_URL}/history/?device_id=${encodeURIComponent(deviceId)}`, {
        headers: {
          "X-Device-Id": deviceId
        }
      });
      if (res.ok) {
        const data = await res.json();
        setHistory(data);
      }
    } catch (err) {
      console.warn("Could not load history from backend:", err);
    }
  };

  useEffect(() => {
    fetchRoles();
    fetchHistory();
    fetchAIStats();
  }, []);

  // Smooth scroll to results when analysis is ready
  useEffect(() => {
    if (result && resultRef.current) {
      setTimeout(() => {
        resultRef.current.scrollIntoView({ behavior: "smooth", block: "start" });
      }, 120);
    }
  }, [result]);

  // Adjust body class for mobile vertical centering when starting vs full page when results are visible
  useEffect(() => {
    if (result) {
      document.body.classList.add("has-result");
      document.body.classList.remove("is-starting");
    } else {
      document.body.classList.add("is-starting");
      document.body.classList.remove("has-result");
    }
  }, [result]);

  // Lock body scroll when clear history modal is open so mobile view stays stable
  useEffect(() => {
    if (showConfirmModal) {
      document.body.style.overflow = "hidden";
    } else {
      document.body.style.overflow = "";
    }
    return () => {
      document.body.style.overflow = "";
    };
  }, [showConfirmModal]);

  const handleToggleHistory = () => {
    const nextState = !showHistory;
    setShowHistory(nextState);
    if (nextState) {
      setTimeout(() => {
        if (historyRef.current) {
          historyRef.current.scrollIntoView({ behavior: "smooth", block: "start" });
        }
      }, 120);
    }
  };

  const handleClearResult = () => {
    setResult(null);
    if (error) setError(null);
  };

  const handleAnalyzeResume = async () => {
    if (!file) {
      setError("Please select a resume file before analyzing.");
      return;
    }

    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const deviceId = getOrCreateDeviceId();
      const formData = new FormData();
      formData.append("resume", file);
      formData.append("job_type", jobType);
      formData.append("role_name", roleName);
      formData.append("device_id", deviceId);
      if (jobDescription && jobDescription.trim().length > 0) {
        formData.append("job_description", jobDescription.trim());
      }

      const response = await fetch(`${API_BASE_URL}/screen/`, {
        method: "POST",
        headers: {
          "X-Device-Id": deviceId
        },
        body: formData,
      });

      const contentType = response.headers.get("content-type") || "";
      if (!contentType.includes("application/json")) {
        throw new Error(
          "Unable to communicate with the Django backend. Please verify your Django server is running at http://127.0.0.1:8000."
        );
      }

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || `Server responded with status ${response.status}`);
      }

      setResult(data);
      fetchHistory(); // Refresh history with latest entry for this device
      fetchAIStats(); // Refresh AI learned skills count in real-time
    } catch (err) {
      console.error("Resume analysis error:", err);
      setError(
        err.message.includes("Failed to fetch")
          ? "Unable to connect to Django backend server. Please verify backend is running at http://127.0.0.1:8000."
          : err.message
      );
    } finally {
      setLoading(false);
    }
  };

  const handleConfirmClearHistory = async () => {
    setShowConfirmModal(false);
    try {
      const deviceId = getOrCreateDeviceId();
      const res = await fetch(`${API_BASE_URL}/history/clear/`, {
        method: "DELETE",
        headers: {
          "Content-Type": "application/json",
          "X-Device-Id": deviceId
        },
        body: JSON.stringify({ device_id: deviceId })
      });
      if (res.ok) {
        setHistory([]);
      }
    } catch (err) {
      console.error("Error clearing history:", err);
    }
  };

  return (
    <div className={`app-layout ${result ? "has-result-view" : "starting-view"}`}>
      {/* Top Header */}
      <header className="app-header">
        <div className="brand">
          <span className="brand-logo">📄</span>
          <div>
            <h1>ResumeIQ</h1>
            <p className="subtitle">AI & Intelligent Resume Screening System</p>
          </div>
        </div>

        <div className="header-actions">
          {/* Real-time AI Status Badge */}
          <div
            className="ai-status-pill"
            title="AI Screening Engine Active"
          >
            <span className="pulse-dot"></span>
            <span className="ai-pill-text">🧠 AI Active</span>
          </div>

          <button
            className="history-toggle-btn"
            onClick={handleToggleHistory}
          >
            {showHistory ? "✕ Close History" : `📜 History (${history.length})`}
          </button>
        </div>
      </header>

      {/* Main Content Area */}
      <main className="main-content">
        {error && (
          <div className="alert-error">
            <span className="alert-icon">⚠️</span>
            <div className="alert-text">{error}</div>
            <button className="alert-dismiss" onClick={() => setError(null)}>
              ✕
            </button>
          </div>
        )}

        <ResumeForm
          file={file}
          setFile={(f) => {
            setFile(f);
            setResult(null);
            if (error) setError(null);
          }}
          jobType={jobType}
          setJobType={(jt) => {
            setJobType(jt);
            setResult(null);
          }}
          roleName={roleName}
          setRoleName={(r) => {
            setRoleName(r);
            setResult(null);
          }}
          jobDescription={jobDescription}
          setJobDescription={(jd) => {
            setJobDescription(jd);
            setResult(null);
          }}
          availableRoles={availableRoles}
          onSubmit={handleAnalyzeResume}
          loading={loading}
          onClearResult={handleClearResult}
        />

        {/* Results Component with smooth scroll and entrance */}
        {file && result && (
          <div ref={resultRef} className="results-wrapper">
            <Result result={result} />
          </div>
        )}

        {/* History Drawer / Modal */}
        {showHistory && (
          <div ref={historyRef} className="history-card">
            <div className="history-header">
              <h2>Recent Screenings</h2>
              {history.length > 0 && (
                <button
                  className="clear-history-btn"
                  onClick={() => setShowConfirmModal(true)}
                >
                  Clear History
                </button>
              )}
            </div>

            {history.length === 0 ? (
              <p className="empty-text">No screening records found yet.</p>
            ) : (
              <div className="history-table-wrapper">
                <table className="history-table">
                  <thead>
                    <tr>
                      <th>Candidate</th>
                      <th>Target Role</th>
                      <th>Track</th>
                      <th>Score</th>
                      <th>Eligibility Verdict</th>
                      <th>Date</th>
                      <th>Action</th>
                    </tr>
                  </thead>
                  <tbody>
                    {history.map((item) => (
                      <tr key={item.id}>
                        <td className="cell-candidate">
                          <strong>{item.candidate_name || "Candidate"}</strong>
                          <small className="cell-filename-sub">{item.file_name || "Resume"}</small>
                        </td>
                        <td className="cell-role">
                          <span className="badge-role">{item.role_name || "Software"}</span>
                        </td>
                        <td>
                          <span className="badge-domain">{item.job_type}</span>
                        </td>
                        <td>
                          <span
                            className={`badge-score ${
                              item.score >= 75
                                ? "high"
                                : item.score >= 50
                                ? "mid"
                                : item.score >= 30
                                ? "warning"
                                : "low"
                            }`}
                          >
                            {item.score}%
                          </span>
                        </td>
                        <td className="cell-status">
                          <span className="badge-eligibility">
                            {item.eligibility_status || (item.score >= 60 ? "Eligible" : "Needs Review")}
                          </span>
                        </td>
                        <td className="cell-date">{item.created_at}</td>
                        <td>
                          <button
                            className="view-btn"
                            onClick={() => {
                              setFile({ name: item.file_name || "Resume.pdf", size: 0 });
                              setJobType(
                                item.job_type === "Job Description"
                                  ? "JD"
                                  : item.job_type === "Non-IT"
                                  ? "NON_IT"
                                  : "IT"
                              );
                              if (item.role_name) setRoleName(item.role_name);
                              if (item.job_description) setJobDescription(item.job_description);
                              setResult(item);
                              window.scrollTo({ top: 0, behavior: "smooth" });
                            }}
                          >
                            View
                          </button>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </div>
        )}
      </main>

      {/* Modern Centered Confirmation Modal */}
      {showConfirmModal &&
        ReactDOM.createPortal(
          <div
            className="modal-backdrop"
            onClick={() => setShowConfirmModal(false)}
          >
            <div className="modal-box" onClick={(e) => e.stopPropagation()}>
              <div className="modal-icon">🗑️</div>
              <h3>Clear All History?</h3>
              <p>
                Are you sure you want to delete all saved resume screening records?
                This action cannot be undone.
              </p>
              <div className="modal-actions">
                <button
                  className="modal-btn-cancel"
                  onClick={() => setShowConfirmModal(false)}
                >
                  Cancel
                </button>
                <button
                  className="modal-btn-confirm"
                  onClick={handleConfirmClearHistory}
                >
                  Yes, Clear All
                </button>
              </div>
            </div>
          </div>,
          document.body
        )}

      <footer className="app-footer">
        <p>ResumeIQ • Autonomous AI Skill Learning & Candidate Screening Platform</p>
      </footer>
    </div>
  );
}

export default App;
