import React, { useRef, useState } from "react";

export const DEFAULT_ROLES = {
  IT: [
    { id: "full-stack", name: "Full Stack Developer" },
    { id: "backend", name: "Backend Developer" },
    { id: "frontend", name: "Frontend Developer" },
    { id: "data-science", name: "Data Scientist / ML Engineer" },
    { id: "devops", name: "DevOps / Cloud Engineer" },
    { id: "data-analyst", name: "Data Analyst" },
    { id: "qa-tester", name: "QA / Automation Tester" },
    { id: "cybersecurity", name: "Cybersecurity Analyst" },
    { id: "mobile-dev", name: "Mobile App Developer" },
    { id: "software-engineer", name: "Software Engineer (General)" }
  ],
  NON_IT: [
    { id: "accountant", name: "Accountant / Financial Analyst" },
    { id: "digital-marketing", name: "Digital Marketing Specialist" },
    { id: "hr-executive", name: "Human Resources (HR) Executive" },
    { id: "sales-bd", name: "Sales & Business Development" },
    { id: "operations", name: "Operations / Supply Chain Manager" },
    { id: "customer-support", name: "Customer Support Specialist" },
    { id: "business-analyst", name: "Business Analyst (Non-IT)" }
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
      {/* 1. Target Industry / Domain - Old Style Clean Dropdown */}
      <div className="form-group">
        <label htmlFor="job-type-select">Target Industry / Domain</label>
        <select
          id="job-type-select"
          value={jobType}
          onChange={(e) => handleDomainChange(e.target.value)}
          disabled={loading}
        >
          <option value="IT">IT & Software Engineering</option>
          <option value="NON_IT">Non-IT (Finance, Accounts, Sales, Ops)</option>
        </select>
      </div>

      {/* 2. Target Job Role - Clean Dropdown + Compact Role Chips */}
      {rolesList && rolesList.length > 0 && (
        <div className="form-group role-selection-group">
          <div className="role-label-row">
            <label htmlFor="role-select">
              Target Job Role ({activeDomain === "IT" ? "IT Track" : "Non-IT Track"})
            </label>
            <span className="current-role-badge">{roleName}</span>
          </div>

          <select
            id="role-select"
            value={roleName}
            onChange={(e) => {
              setRoleName(e.target.value);
              if (onClearResult) onClearResult();
            }}
            disabled={loading}
          >
            {rolesList.map((r) => (
              <option key={r.id || r.name} value={r.name}>
                {r.name}
              </option>
            ))}
          </select>

          {/* Compact clickable role chips */}
          <div className="role-quick-chips">
            {rolesList.map((r) => {
              const isSelected = roleName === r.name || roleName === r.id;
              return (
                <button
                  key={r.id || r.name}
                  type="button"
                  className={`quick-chip ${isSelected ? "active" : ""}`}
                  onClick={() => {
                    setRoleName(r.name);
                    if (onClearResult) onClearResult();
                  }}
                  disabled={loading}
                >
                  {r.name}
                </button>
              );
            })}
          </div>
        </div>
      )}

      {/* 3. Upload Candidate Resume Dropzone */}
      <div className="form-group">
        <label>Upload Candidate Resume</label>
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
          <label className="jd-label">Job Description (Optional)</label>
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
              💡 <em>Optional:</em> Paste the job description or role requirements below to benchmark candidate skills specifically against this JD.
            </p>
            <textarea
              className="jd-textarea"
              placeholder="Paste job description here... (e.g., Looking for a developer with React, Python, Docker, AWS...)"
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

      {/* 5. Submit Button */}
      <button
        className={`submit-btn ${loading ? "loading" : ""}`}
        onClick={onSubmit}
        disabled={loading || !file}
      >
        {loading ? (
          <>
            <span className="spinner"></span> Analyzing Resume for {roleName || "Selected Role"}...
          </>
        ) : (
          `🔍 Analyze Resume for ${roleName || "Selected Role"}`
        )}
      </button>
    </div>
  );
}

export default ResumeForm;
