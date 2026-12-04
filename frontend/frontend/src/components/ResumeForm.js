import React, { useRef, useState, useEffect } from "react";
import ReactDOM from "react-dom";

export const DOMAIN_OPTIONS = [
  {
    id: "IT",
    title: "IT & Technology",
    subtitle: "Software, Cloud, AI & Engineering",
    icon: "💻"
  },
  {
    id: "NON_IT",
    title: "Non-IT & Corporate",
    subtitle: "Finance, HR, Sales, Operations",
    icon: "💼"
  },
  {
    id: "JD",
    title: "Direct Job Description Match",
    subtitle: "Custom JD Requirements & Skill Gap",
    icon: "📋"
  }
];

export const DEFAULT_ROLES = {
  IT: [
    { id: "software-developer", name: "Software Developer", icon: "💻", desc: "Python, JavaScript, React, Node.js, Web & Software Development" },
    { id: "full-stack", name: "Full Stack Developer", icon: "🌐", desc: "Frontend, Backend & Database development" },
    { id: "ai-engineer", name: "AI / Machine Learning Engineer", icon: "🤖", desc: "Deep Learning, PyTorch, TensorFlow & Neural Networks" },
    { id: "genai-engineer", name: "Generative AI & LLM Engineer", icon: "✨", desc: "LangChain, RAG, Vector DBs, Prompt Engineering & LLMs" },
    { id: "backend", name: "Backend Developer", icon: "⚙️", desc: "APIs, microservices, databases & server architecture" },
    { id: "frontend", name: "Frontend Developer", icon: "🎨", desc: "React, UI/UX, responsive design & web apps" },
    { id: "data-scientist", name: "Data Scientist", icon: "🧪", desc: "Statistics, predictive modeling & business intelligence" },
    { id: "devops", name: "DevOps & Cloud Architect", icon: "☁️", desc: "CI/CD, Docker, Kubernetes & AWS/Cloud infrastructure" },
    { id: "data-analyst", name: "Data Analyst", icon: "📊", desc: "SQL, Excel, Business intelligence & Tableau/Power BI" },
    { id: "big-data", name: "Big Data Engineer", icon: "🗄️", desc: "Apache Spark, Hadoop, Kafka, ETL pipelines & Data Lakes" },
    { id: "cybersecurity", name: "Cybersecurity & InfoSec Analyst", icon: "🛡️", desc: "Network security, vulnerability assessment & info-sec" },
    { id: "qa-tester", name: "QA & Automation Testing Engineer", icon: "🔍", desc: "Test automation, Selenium, regression & test suites" },
    { id: "mobile-dev", name: "Mobile App Developer (iOS / Android)", icon: "📱", desc: "Flutter, React Native, iOS & Android development" },
    { id: "network-sysadmin", name: "Network & Systems Administrator", icon: "🌐", desc: "Linux, Windows Server, Active Directory, DNS & firewalls" },
    { id: "dba", name: "Database Administrator (DBA)", icon: "💾", desc: "PostgreSQL, MySQL, Oracle, indexing & replication" },
    { id: "ui-ux-dev", name: "UI / UX Designer & Frontend Tech", icon: "🎯", desc: "Figma, design systems, wireframing & responsive web" },
    { id: "software-engineer", name: "Software Engineer (Core Systems)", icon: "🚀", desc: "Core algorithms, data structures & memory systems" }
  ],
  NON_IT: [
    { id: "ca-finance", name: "Chartered Accountant / Financial Analyst", icon: "💰", desc: "Tally, financial modeling, auditing & taxation" },
    { id: "investment-banking", name: "Investment Banking & Equity Research", icon: "📈", desc: "DCF valuation, M&A due diligence & financial analysis" },
    { id: "digital-marketing", name: "Digital Marketing & Growth Specialist", icon: "🚀", desc: "SEO, social media, performance marketing & analytics" },
    { id: "seo-content", name: "SEO, Content & Social Media Strategist", icon: "✍️", desc: "Content strategy, keyword research & copywriting" },
    { id: "hr-generalist", name: "HR Generalist & Talent Acquisition", icon: "👥", desc: "Recruitment, payroll, talent acquisition & employee relations" },
    { id: "b2b-sales", name: "Corporate B2B Sales & Account Executive", icon: "🤝", desc: "Lead generation, B2B sales & CRM pipeline management" },
    { id: "supply-chain", name: "Supply Chain & Logistics Operations Manager", icon: "📦", desc: "Logistics, inventory management & procurement" },
    { id: "customer-success", name: "Customer Success & Relationship Specialist", icon: "🎧", desc: "Client communication, ticket resolution & customer care" },
    { id: "business-analyst", name: "Business Analyst (Corporate)", icon: "📋", desc: "Process modeling, stakeholder alignment & requirements" },
    { id: "legal-compliance", name: "Corporate Legal & Compliance Specialist", icon: "⚖️", desc: "Contract management, regulatory compliance & risk" },
    { id: "admin-ops", name: "Executive Administrative & Office Operations", icon: "🏢", desc: "Office facilities, scheduling, budgeting & coordination" }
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
  const dropdownRef = useRef(null);
  const [isDropdownOpen, setIsDropdownOpen] = useState(false);
  const [showRoleModal, setShowRoleModal] = useState(false);
  const [showJdModal, setShowJdModal] = useState(false);
  const [tempJdText, setTempJdText] = useState(jobDescription || "");
  const [customRoleInput, setCustomRoleInput] = useState("");
  const [isCustomMode, setIsCustomMode] = useState(false);

  useEffect(() => {
    const handleClickOutside = (event) => {
      if (dropdownRef.current && !dropdownRef.current.contains(event.target)) {
        setIsDropdownOpen(false);
      }
    };
    document.addEventListener("mousedown", handleClickOutside);
    document.addEventListener("touchstart", handleClickOutside);
    return () => {
      document.removeEventListener("mousedown", handleClickOutside);
      document.removeEventListener("touchstart", handleClickOutside);
    };
  }, []);

  useEffect(() => {
    const isAnyModalOpen = showRoleModal || showJdModal;
    if (isAnyModalOpen) {
      document.body.style.overflow = "hidden";
    } else {
      document.body.style.overflow = "";
    }

    const handleEsc = (e) => {
      if (e.key === "Escape") {
        setShowRoleModal(false);
        setShowJdModal(false);
      }
    };

    if (isAnyModalOpen) {
      document.addEventListener("keydown", handleEsc);
    }

    return () => {
      document.body.style.overflow = "";
      document.removeEventListener("keydown", handleEsc);
    };
  }, [showRoleModal, showJdModal]);

  const selectedDomainObj = DOMAIN_OPTIONS.find((opt) => opt.id === jobType);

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
      setShowRoleModal(true);
    } else if (newVal === "JD") {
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
      {/* 1. Custom 100% Responsive Target Industry / Domain Dropdown */}
      <div className="form-group">
        <label>Target Industry / Domain</label>
        <div className="custom-dropdown-container" ref={dropdownRef}>
          <button
            type="button"
            className={`custom-dropdown-trigger ${isDropdownOpen ? "open" : ""} ${!jobType ? "placeholder" : ""}`}
            onClick={() => !loading && setIsDropdownOpen(!isDropdownOpen)}
            disabled={loading}
            aria-haspopup="listbox"
            aria-expanded={isDropdownOpen}
          >
            <div className="dropdown-trigger-content">
              <span className="dropdown-trigger-icon">
                {selectedDomainObj ? selectedDomainObj.icon : "🌐"}
              </span>
              <div className="dropdown-trigger-text">
                <span className="dropdown-trigger-title">
                  {selectedDomainObj
                    ? selectedDomainObj.title
                    : "-- Select Your Screening Domain / Mode --"}
                </span>
                {selectedDomainObj && (
                  <span className="dropdown-trigger-sub">
                    {selectedDomainObj.subtitle}
                  </span>
                )}
              </div>
            </div>
            <span className={`dropdown-chevron ${isDropdownOpen ? "rotate" : ""}`}>
              ▾
            </span>
          </button>

          {isDropdownOpen && (
            <div className="custom-dropdown-menu" role="listbox">
              {DOMAIN_OPTIONS.map((opt) => (
                <div
                  key={opt.id}
                  className={`custom-dropdown-option ${jobType === opt.id ? "selected" : ""}`}
                  onClick={() => {
                    handleDomainChange(opt.id);
                    setIsDropdownOpen(false);
                  }}
                  role="option"
                  aria-selected={jobType === opt.id}
                >
                  <span className="option-icon">{opt.icon}</span>
                  <div className="option-info">
                    <span className="option-title">{opt.title}</span>
                    <span className="option-sub">{opt.subtitle}</span>
                  </div>
                  {jobType === opt.id && <span className="option-check">✓</span>}
                </div>
              ))}
            </div>
          )}
        </div>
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
            alert("Please select your screening domain first.");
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
          <span className="submit-btn-content">
            <span>🔍 Analyze Resume</span>
            {roleName && <span className="submit-btn-role-tag">for {roleName}</span>}
          </span>
        )}
      </button>

      {/* ============================================================
          POPUP MODAL 1: Role Selection Popup (Portaled to body)
          ============================================================ */}
      {showRoleModal &&
        ReactDOM.createPortal(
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
                    <h3>Select {activeDomain === "IT" ? "IT & Tech" : "Corporate"} Job Role</h3>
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
                  const isSelected = roleName === r.name && !isCustomMode;
                  return (
                    <button
                      key={r.id || r.name}
                      type="button"
                      className={`modal-role-card ${isSelected ? "selected" : ""}`}
                      onClick={() => {
                        setIsCustomMode(false);
                        handleSelectRole(r.name);
                      }}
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

                {/* Others / Custom Role Option */}
                <button
                  type="button"
                  className={`modal-role-card ${isCustomMode || (!rolesList.some((r) => r.name === roleName) && roleName) ? "selected" : ""}`}
                  onClick={() => {
                    setIsCustomMode(true);
                    if (!rolesList.some((r) => r.name === roleName) && roleName) {
                      setCustomRoleInput(roleName);
                    }
                  }}
                >
                  <span className="modal-role-icon">✏️</span>
                  <div className="modal-role-details">
                    <strong>Others (Custom Job Role)</strong>
                    <small>Type your own specific role (e.g. DevOps Engineer, Flutter Developer)</small>
                  </div>
                  {(isCustomMode || (!rolesList.some((r) => r.name === roleName) && roleName)) && (
                    <span className="modal-selected-check">✓</span>
                  )}
                </button>
              </div>

              {/* Custom Role Input Box */}
              {(isCustomMode || (!rolesList.some((r) => r.name === roleName) && roleName)) && (
                <div className="modal-custom-role-section">
                  <label className="modal-custom-role-label">
                    <span>🎯 Enter Custom Job Role:</span>
                  </label>
                  <div className="modal-custom-role-input-row">
                    <input
                      type="text"
                      className="modal-custom-role-input"
                      placeholder="e.g. DevOps Engineer, Flutter Developer, UI/UX Designer..."
                      value={customRoleInput}
                      onChange={(e) => setCustomRoleInput(e.target.value)}
                      onKeyDown={(e) => {
                        if (e.key === "Enter" && customRoleInput.trim()) {
                          e.preventDefault();
                          handleSelectRole(customRoleInput.trim());
                        }
                      }}
                      autoFocus
                    />
                    <button
                      type="button"
                      className="modal-custom-role-btn"
                      onClick={() => {
                        if (customRoleInput.trim()) {
                          handleSelectRole(customRoleInput.trim());
                        }
                      }}
                      disabled={!customRoleInput.trim()}
                    >
                      Apply Role
                    </button>
                  </div>
                </div>
              )}

              <div className="modal-footer">
                <button
                  type="button"
                  className="modal-btn-cancel modal-role-close-btn"
                  onClick={() => setShowRoleModal(false)}
                >
                  Close
                </button>
              </div>
            </div>
          </div>,
          document.body
        )}

      {/* ============================================================
          POPUP MODAL 2: Job Description Popup (Portaled to body)
          ============================================================ */}
      {showJdModal &&
        ReactDOM.createPortal(
          <div className="modal-backdrop" onClick={() => setShowJdModal(false)}>
            <div
              className="modal-box modal-jd-picker"
              onClick={(e) => e.stopPropagation()}
            >
              <div className="modal-header">
                <div className="modal-header-text">
                  <span className="modal-title-icon">📋</span>
                  <div>
                    <h3>Target Job Description</h3>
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
                  placeholder="Paste the job description or role requirements here... (e.g. Looking for a Python/AI Engineer with experience in PyTorch, LangChain, Docker, AWS...)"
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
                  className="modal-btn-confirm modal-jd-apply-btn"
                  onClick={handleSaveJd}
                >
                  ✓ Apply Job Description
                </button>
              </div>
            </div>
          </div>,
          document.body
        )}
    </div>
  );
}

export default ResumeForm;
