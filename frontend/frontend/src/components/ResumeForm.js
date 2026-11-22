import React, { useRef, useState } from "react";

export const DEFAULT_ROLES = {
  IT: [
    { id: "full-stack", name: "Full Stack Developer", icon: "💻", desc: "Frontend, Backend & Database development" },
    { id: "backend", name: "Backend Developer", icon: "⚙️", desc: "APIs, microservices, databases & server architecture" },
    { id: "frontend", name: "Frontend Developer", icon: "🎨", desc: "React, UI/UX, responsive design & web apps" },
    { id: "data-science", name: "Data Scientist / ML Engineer", icon: "🧪", desc: "Machine Learning, predictive models & AI pipelines" },
    { id: "devops", name: "DevOps / Cloud Engineer", icon: "☁️", desc: "CI/CD, Docker, Kubernetes & Cloud infrastructure" },
    { id: "data-analyst", name: "Data Analyst", icon: "📊", desc: "SQL, Excel, Business intelligence & Tableau/Power BI" },
    { id: "qa-tester", name: "QA / Automation Tester", icon: "🔍", desc: "Test automation, Selenium, regression & test suites" },
    { id: "cybersecurity", name: "Cybersecurity Analyst", icon: "🛡️", desc: "Network security, vulnerability assessment & info-sec" },
    { id: "mobile-dev", name: "Mobile App Developer", icon: "📱", desc: "Flutter, React Native, iOS & Android development" },
    { id: "software-engineer", name: "Software Engineer (General)", icon: "🚀", desc: "Core algorithms, data structures & OOP" }
  ],
  NON_IT: [
    { id: "accountant", name: "Accountant / Financial Analyst", icon: "💰", desc: "Tally, financial modeling, auditing & taxation" },
    { id: "digital-marketing", name: "Digital Marketing Specialist", icon: "📈", desc: "SEO, social media, performance marketing & analytics" },
    { id: "hr-executive", name: "Human Resources (HR) Executive", icon: "👥", desc: "Recruitment, payroll, talent acquisition & employee relations" },
    { id: "sales-bd", name: "Sales & Business Development", icon: "🤝", desc: "Lead generation, B2B sales & CRM pipeline management" },
    { id: "operations", name: "Operations / Supply Chain Manager", icon: "📦", desc: "Logistics, inventory management & process optimization" },
    { id: "customer-support", name: "Customer Support Specialist", icon: "🎧", desc: "Client communication, ticket resolution & customer care" },
    { id: "business-analyst", name: "Business Analyst (Non-IT)", icon: "📋", desc: "Process modeling, stakeholder alignment & requirements" }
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
  const [showRoleModal, setShowRoleModal] = useState(false);
  const [showJdModal, setShowJdModal] = useState(false);
  const [tempJdText, setTempJdText] = useState(jobDescription || "");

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

  const handleDomainChange = (newVal) => {
    setJobType(newVal);
    if (onClearResult) onClearResult();

    if (newVal === "IT" || newVal === "NON_IT") {
      const domainRoles =
        (availableRoles && availableRoles[newVal]) ||
        DEFAULT_ROLES[newVal] ||
        [];
      if (domainRoles.length > 0) {
        setRoleName(domainRoles[0].name);
      }
      // Immediately open role popup so user can choose which role!
      setShowRoleModal(true);
    } else if (newVal === "JD") {
      // Immediately open JD popup so user can paste their job description!
      setTempJdText(jobDescription || "");
      setShowJdModal(true);
    }
  };

  const handleSelectRole = (chosenRoleName) => {
    setRoleName(chosenRoleName);
    setShowRoleModal(false);
    if (onClearResult) onClearResult();
  };

  const handleOpenJdModal = () => {
    setTempJdText(jobDescription || "");
    setShowJdModal(true);
  };

  const handleSaveJd = () => {
    setJobDescription(tempJdText.trim());
    setShowJdModal(false);
    if (onClearResult) onClearResult();
  };

  const handleClearJd = () => {
    setJobDescription("");
    setTempJdText("");
    setShowJdModal(false);
    if (onClearResult) onClearResult();
  };

  const formatFileSize = (bytes) => {
    if (!bytes) return "0 B";
    if (bytes < 1024) return bytes + " B";
    if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + " KB";
    return (bytes / (1024 * 1024)).toFixed(1) + " MB";
  };

  const jdWordCount = jobDescription
    ? jobDescription.trim().split(/\s+/).filter(Boolean).length
    : 0;

  return (
    <div className="form-card">
      {/* 1. Target Industry / Domain Dropdown with placeholder & options */}
      <div className="form-group">
        <label htmlFor="job-type-select">Target Industry / Domain</label>
        <select
          id="job-type-select"
          value={jobType}
          onChange={(e) => handleDomainChange(e.target.value)}
          disabled={loading}
          className={!jobType ? "select-placeholder" : ""}
        >
          <option value="">-- Select your domain --</option>
          <option value="IT">IT & Software Engineering</option>
          <option value="NON_IT">Non-IT (Finance, Accounts, Sales, Ops)</option>
          <option value="JD">I have a Job Description</option>
        </select>
      </div>

      {/* 2. Sub-Row: ONLY shown AFTER a selection is made! */}
      {jobType && (
        <div className="form-options-row">
          {/* For IT or Non-IT: Show Target Role with Change button */}
          {(jobType === "IT" || jobType === "NON_IT") && (
            <div className="option-item">
              <span className="option-label">Target Role:</span>
              <button
                type="button"
                className="role-selector-btn"
                onClick={() => setShowRoleModal(true)}
                disabled={loading}
                title="Click to change target role"
              >
                <span className="role-btn-name">🎯 {roleName || "Select Role"}</span>
                <span className="role-btn-change">Change ▾</span>
              </button>
            </div>
          )}

          {/* For JD Mode: Show JD status with Edit / Paste button */}
          {jobType === "JD" && (
            <div className="option-item">
              <span className="option-label">Job Description:</span>
              {jobDescription && jobDescription.trim().length > 0 ? (
                <div className="jd-applied-group">
                  <button
                    type="button"
                    className="jd-applied-badge"
                    onClick={handleOpenJdModal}
                    disabled={loading}
                    title="Click to view/edit attached Job Description"
                  >
                    ✓ JD Attached ({jdWordCount} words) ✏️
                  </button>
                  <button
                    type="button"
                    className="jd-quick-clear-btn"
                    onClick={() => setJobDescription("")}
                    disabled={loading}
                    title="Remove Job Description"
                  >
                    ✕
                  </button>
                </div>
              ) : (
                <button
                  type="button"
                  className="jd-open-popup-btn"
                  onClick={handleOpenJdModal}
                  disabled={loading}
                >
                  📋 Paste Job Description
                </button>
              )}
            </div>
          )}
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

      {/* Submit Button */}
      <button
        className={`submit-btn ${loading ? "loading" : ""}`}
        onClick={() => {
          if (!jobType) {
            alert("Please select your domain first (IT, Non-IT, or I have a Job Description).");
            return;
          }
          if (jobType === "JD" && (!jobDescription || jobDescription.trim().length < 15)) {
            setShowJdModal(true);
            return;
          }
          onSubmit();
        }}
        disabled={loading || !file}
      >
        {loading ? (
          <>
            <span className="spinner"></span> Analyzing Resume...
          </>
        ) : !jobType ? (
          "🔍 Select Domain to Analyze"
        ) : jobType === "JD" ? (
          "🔍 Analyze Resume Against Job Description"
        ) : (
          `🔍 Analyze Resume for ${roleName || "Selected Role"}`
        )}
      </button>

      {/* ============================================================
          POPUP MODAL 1: Role Selection Popup
          ============================================================ */}
      {showRoleModal && (
        <div className="modal-backdrop" onClick={() => setShowRoleModal(false)}>
          <div
            className="modal-box modal-role-picker"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="modal-header">
              <div className="modal-header-text">
                <span className="modal-title-icon">
                  {activeDomain === "IT" ? "💻" : "💼"}
                </span>
                <div>
                  <h3>Select {activeDomain === "IT" ? "IT" : "Non-IT"} Job Role</h3>
                  <p>Choose which specific role you want to evaluate the candidate against:</p>
                </div>
              </div>
              <button
                type="button"
                className="modal-close-x"
                onClick={() => setShowRoleModal(false)}
              >
                ✕
              </button>
            </div>

            <div className="modal-roles-grid">
              {rolesList.map((r) => {
                const isSelected = roleName === r.name;
                return (
                  <button
                    key={r.id || r.name}
                    type="button"
                    className={`modal-role-card ${isSelected ? "selected" : ""}`}
                    onClick={() => handleSelectRole(r.name)}
                  >
                    <span className="modal-role-icon">{r.icon || "📌"}</span>
                    <div className="modal-role-details">
                      <strong>{r.name}</strong>
                      {r.desc && <small>{r.desc}</small>}
                    </div>
                    {isSelected && <span className="modal-selected-check">✓</span>}
                  </button>
                );
              })}
            </div>

            <div className="modal-footer">
              <button
                type="button"
                className="modal-btn-cancel"
                onClick={() => setShowRoleModal(false)}
              >
                Close
              </button>
            </div>
          </div>
        </div>
      )}

      {/* ============================================================
          POPUP MODAL 2: Job Description Popup
          ============================================================ */}
      {showJdModal && (
        <div className="modal-backdrop" onClick={() => setShowJdModal(false)}>
          <div
            className="modal-box modal-jd-picker"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="modal-header">
              <div className="modal-header-text">
                <span className="modal-title-icon">📋</span>
                <div>
                  <h3>Job Description (Optional)</h3>
                  <p>Paste the job requirements to benchmark candidate skills specifically against this JD:</p>
                </div>
              </div>
              <button
                type="button"
                className="modal-close-x"
                onClick={() => setShowJdModal(false)}
              >
                ✕
              </button>
            </div>

            <div className="modal-jd-body">
              <textarea
                className="modal-jd-textarea"
                placeholder="Paste the job description or role requirements here... (e.g. Looking for a Python Developer with 3+ years experience in Django, React, AWS, Docker...)"
                rows={7}
                value={tempJdText}
                onChange={(e) => setTempJdText(e.target.value)}
                autoFocus
              />
              <div className="modal-jd-meta">
                <span className="modal-jd-count">
                  {tempJdText.trim() ? tempJdText.trim().split(/\s+/).filter(Boolean).length : 0} words entered
                </span>
                {tempJdText.trim() && (
                  <button
                    type="button"
                    className="modal-jd-clear-text"
                    onClick={() => setTempJdText("")}
                  >
                    Clear Text
                  </button>
                )}
              </div>
            </div>

            <div className="modal-footer">
              {jobDescription && (
                <button
                  type="button"
                  className="modal-btn-danger"
                  onClick={handleClearJd}
                >
                  Remove JD
                </button>
              )}
              <button
                type="button"
                className="modal-btn-cancel"
                onClick={() => setShowJdModal(false)}
              >
                Cancel
              </button>
              <button
                type="button"
                className="modal-btn-confirm"
                onClick={handleSaveJd}
              >
                ✓ Apply Job Description
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default ResumeForm;
