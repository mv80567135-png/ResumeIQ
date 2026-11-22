import React, { useRef, useState } from "react";

export const DEFAULT_ROLES = {
  IT: [
    { id: "full-stack", name: "Full Stack Developer", icon: "💻" },
    { id: "backend", name: "Backend Developer", icon: "⚙️" },
    { id: "frontend", name: "Frontend Developer", icon: "🎨" },
    { id: "data-science", name: "Data Scientist / ML Engineer", icon: "🧪" },
    { id: "devops", name: "DevOps / Cloud Engineer", icon: "☁️" },
    { id: "data-analyst", name: "Data Analyst", icon: "📊" },
    { id: "qa-tester", name: "QA / Automation Tester", icon: "🔍" },
    { id: "cybersecurity", name: "Cybersecurity Analyst", icon: "🛡️" },
    { id: "mobile-dev", name: "Mobile App Developer", icon: "📱" },
    { id: "software-engineer", name: "Software Engineer (General)", icon: "🚀" }
  ],
  NON_IT: [
    { id: "accountant", name: "Accountant / Financial Analyst", icon: "💰" },
    { id: "digital-marketing", name: "Digital Marketing Specialist", icon: "📈" },
    { id: "hr-executive", name: "Human Resources (HR) Executive", icon: "👥" },
    { id: "sales-bd", name: "Sales & Business Development", icon: "🤝" },
    { id: "operations", name: "Operations / Supply Chain Manager", icon: "📦" },
    { id: "customer-support", name: "Customer Support Specialist", icon: "🎧" },
    { id: "business-analyst", name: "Business Analyst (Non-IT)", icon: "📋" }
  ]
};

function ResumeForm({
  file,
  setFile,
  jobType,
  setJobType,
  roleName,
  setRoleName,
  jobDescription,
  setJobDescription,
  availableRoles,
  onSubmit,
  loading,
  onClearResult
}) {
  const fileInputRef = useRef(null);
  const [showJdInput, setShowJdInput] = useState(false);

  const activeDomain = jobType === "NON_IT" ? "NON_IT" : "IT";
  const rolesList =
    (availableRoles && availableRoles[activeDomain]) ||
    DEFAULT_ROLES[activeDomain] ||
    [];

  const handleFileChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
      if (onClearResult) onClearResult();
    }
  };

  const handleClearFile = () => {
    setFile(null);
    if (fileInputRef.current) {
      fileInputRef.current.value = "";
    }
    if (onClearResult) onClearResult();
  };

  const handleDomainChange = (newDomain) => {
    setJobType(newDomain);
    const domainRoles =
      (availableRoles && availableRoles[newDomain]) ||
      DEFAULT_ROLES[newDomain] ||
      [];
    if (domainRoles.length > 0) {
      setRoleName(domainRoles[0].name);
    }
    if (onClearResult) onClearResult();
  };

  const formatFileSize = (bytes) => {
    if (!bytes) return "0 B";
    if (bytes < 1024) return bytes + " B";
    if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + " KB";
    return (bytes / (1024 * 1024)).toFixed(1) + " MB";
  };

  return (
    <div className="form-card">
      {/* 1. Industry / Domain Selection */}
      <div className="form-group">
        <label className="section-label">
          <span className="step-badge">1</span> Select Industry Track
        </label>
        <div className="domain-toggle-container">
          <button
            type="button"
            className={`domain-btn ${activeDomain === "IT" ? "active" : ""}`}
            onClick={() => handleDomainChange("IT")}
            disabled={loading}
          >
            <span className="domain-icon">💻</span>
            <div className="domain-text">
              <strong>IT & Software</strong>
              <small>Development, Cloud, AI, QA, Data</small>
            </div>
          </button>

          <button
            type="button"
            className={`domain-btn ${activeDomain === "NON_IT" ? "active" : ""}`}
            onClick={() => handleDomainChange("NON_IT")}
            disabled={loading}
          >
            <span className="domain-icon">💼</span>
            <div className="domain-text">
              <strong>Non-IT Domains</strong>
              <small>Finance, HR, Sales, Marketing, Ops</small>
            </div>
          </button>
        </div>
      </div>

      {/* 2. Specific Job Role Selector */}
      <div className="form-group">
        <div className="role-header-row">
          <label className="section-label">
            <span className="step-badge">2</span> Target Job Role ({activeDomain === "IT" ? "IT Track" : "Non-IT Track"})
          </label>
          <span className="selected-role-pill">Selected: <strong>{roleName}</strong></span>
        </div>

        <div className="roles-chips-grid">
          {rolesList.map((r) => {
            const isSelected = roleName === r.name || roleName === r.id;
            return (
              <button
                key={r.id || r.name}
                type="button"
                className={`role-chip ${isSelected ? "selected" : ""}`}
                onClick={() => {
                  setRoleName(r.name);
                  if (onClearResult) onClearResult();
                }}
                disabled={loading}
              >
                <span className="role-chip-icon">{r.icon || "📌"}</span>
                <span className="role-chip-name">{r.name}</span>
              </button>
            );
          })}
        </div>
      </div>

      {/* 3. Resume File Upload */}
      <div className="form-group">
        <label className="section-label">
          <span className="step-badge">3</span> Upload Candidate Resume
        </label>
        <div
          className={`dropzone ${file ? "has-file" : ""}`}
          onClick={() => fileInputRef.current?.click()}
        >
          <input
            ref={fileInputRef}
            type="file"
            accept=".pdf,.docx,.txt"
            style={{ display: "none" }}
            onChange={handleFileChange}
            disabled={loading}
          />
          {file ? (
            <div className="file-preview">
              <span className="file-icon">📑</span>
              <div className="file-details">
                <span className="file-name">{file.name}</span>
                <span className="file-size">{formatFileSize(file.size)}</span>
              </div>
              <button
                type="button"
                className="remove-file-btn"
                onClick={(e) => {
                  e.stopPropagation();
                  handleClearFile();
                }}
                title="Remove file"
              >
                ✕
              </button>
            </div>
          ) : (
            <div className="dropzone-placeholder">
              <span className="upload-icon">📤</span>
              <p className="primary-text">Click or drag & drop resume here</p>
              <p className="secondary-text">Supported formats: PDF, DOCX, TXT (Max 10MB)</p>
            </div>
          )}
        </div>
      </div>

      {/* 4. Optional Job Description Input */}
      <div className="form-group jd-section">
        <div className="jd-toggle-header">
          <label className="section-label">
            <span className="step-badge optional">4</span> Job Description (Optional)
          </label>
          <button
            type="button"
            className="jd-toggle-btn"
            onClick={() => setShowJdInput(!showJdInput)}
          >
            {showJdInput ? "▲ Collapse JD" : "+ Add Job Description"}
          </button>
        </div>

        {showJdInput && (
          <div className="jd-input-container">
            <p className="jd-helper-text">
              💡 <em>Optional:</em> Paste the job description or role requirements below. The AI will extract specific required skills, benchmark candidate alignment against the JD, and dynamically learn new skill demands.
            </p>
            <textarea
              className="jd-textarea"
              placeholder="Paste job description here... (e.g., We are looking for a Full Stack Developer with 2+ years of experience in React, Python, Django, PostgreSQL, Docker, and AWS...)"
              rows={4}
              value={jobDescription}
              onChange={(e) => {
                setJobDescription(e.target.value);
                if (onClearResult) onClearResult();
              }}
              disabled={loading}
            />
            {jobDescription && (
              <div className="jd-footer">
                <span className="jd-word-count">
                  {jobDescription.trim().split(/\s+/).filter(Boolean).length} words entered
                </span>
                <button
                  type="button"
                  className="jd-clear-btn"
                  onClick={() => setJobDescription("")}
                >
                  Clear JD
                </button>
              </div>
            )}
          </div>
        )}
      </div>

      {/* Submit Button */}
      <button
        className={`submit-btn ${loading ? "loading" : ""}`}
        onClick={onSubmit}
        disabled={loading || !file}
      >
        {loading ? (
          <>
            <span className="spinner"></span> Analyzing Candidate & Role Alignment...
          </>
        ) : (
          `🔍 Analyze Resume for ${roleName || "Selected Role"}`
        )}
      </button>
    </div>
  );
}

export default ResumeForm;
