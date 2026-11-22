import React, { useState } from "react";

function Result({ result }) {
  const [activeRoleName, setActiveRoleName] = useState(result?.role_name || "");

  if (!result) return null;

  const candidateName = result.candidate_name || "Candidate";
  const allRolesEvaluations = result.all_roles_evaluations || {};

  // If user switched role, get that role's data; otherwise use default result data
  const currentRoleData =
    (activeRoleName && allRolesEvaluations[activeRoleName]) || {
      role_name: result.role_name || "Software Engineer",
      score: result.score || 0,
      eligibility_status: result.eligibility_status,
      ai_insights: result.ai_insights,
      matched_skills: result.matched_skills || [],
      missing_skills: result.missing_skills || [],
      irrelevant_skills: result.irrelevant_skills || [],
    };

  const displayRoleName = currentRoleData.role_name || result.role_name || "Software Engineer";
  const score = currentRoleData.score ?? result.score ?? 0;
  const status = currentRoleData.eligibility_status || result.eligibility_status || (score >= 70 ? "Eligible" : "Needs Upskilling");
  const aiInsights = currentRoleData.ai_insights || result.ai_insights;
  const matchedSkills = currentRoleData.matched_skills || result.matched_skills || [];
  const missingSkills = currentRoleData.missing_skills || result.missing_skills || [];
  const irrelevantSkills = currentRoleData.irrelevant_skills || result.irrelevant_skills || [];
  const newlyLearned = result.newly_discovered_skills || [];

  let statusClass = "status-low";
  let statusIcon = "⚠️";

  if (score >= 75) {
    statusClass = "status-high";
    statusIcon = "🌟";
  } else if (score >= 50) {
    statusClass = "status-mid";
    statusIcon = "✅";
  } else if (score >= 30) {
    statusClass = "status-warning";
    statusIcon = "⚡";
  }

  const hasJdAnalysis =
    result.jd_score !== null &&
    result.jd_score !== undefined &&
    result.job_description &&
    result.job_description.trim().length > 0;

  const rolesAvailable = Object.keys(allRolesEvaluations);

  return (
    <div className="result-card">
      {/* 1. Unique, Modern, High-End Greeting Banner */}
      <div className="candidate-greeting-card">
        <div className="greeting-pill-tag">
          <span className="greeting-sparkle">✨</span>
          <span>AI Candidate Screening Report</span>
        </div>

        <div className="greeting-content-row">
          <div className="greeting-text-wrap">
            <h1 className="greeting-headline">
              <span className="greeting-hi">Hiii</span>{" "}
              <span className="greeting-name">{candidateName}</span>,
            </h1>
            <p className="greeting-role-line">
              your <span className="greeting-role-highlight">{displayRoleName}</span> Resume Score
            </p>
            <div className="greeting-meta-chips">
              <span className="meta-chip">📄 {result.file_name || "Resume"}</span>
              <span className="meta-chip">
                🌐 {result.job_type === "Job Description" ? "Job Description Match" : `${result.job_type} Track`}
              </span>
              <span className="meta-chip">🎯 {displayRoleName}</span>
            </div>
          </div>

          <div className={`greeting-score-display ${statusClass}`}>
            <div className="score-circle">
              <span className="score-val">{score}%</span>
              <span className="score-caption">Match Score</span>
            </div>
          </div>
        </div>
      </div>

      {/* 2. Interactive Role Switcher Options Bar (if multi-role domain) */}
      {rolesAvailable.length > 1 && (
        <div className="role-switcher-card">
          <div className="role-switcher-header">
            <span className="switcher-icon">🎯</span>
            <strong>Compare Match Across Other Roles:</strong>
            <span className="switcher-hint">(Click any role to see instant score & gap analysis)</span>
          </div>
          <div className="role-switcher-chips">
            {rolesAvailable.map((rName) => {
              const roleEval = allRolesEvaluations[rName];
              const isSelected = (activeRoleName || result.role_name) === rName;
              const roleScore = roleEval?.score ?? 0;
              return (
                <button
                  key={rName}
                  type="button"
                  className={`role-switch-btn ${isSelected ? "active" : ""}`}
                  onClick={() => setActiveRoleName(rName)}
                >
                  <span className="role-switch-name">{rName}</span>
                  <span className="role-switch-score">{roleScore}%</span>
                </button>
              );
            })}
          </div>
        </div>
      )}

      {/* 3. Main Eligibility Verdict Banner */}
      <div className={`eligibility-banner ${statusClass}`}>
        <span className="verdict-icon">{statusIcon}</span>
        <div className="verdict-content">
          <h4>Eligibility Verdict: {status}</h4>
          <p className="verdict-desc">
            Evaluated against industry benchmarks for <strong>{displayRoleName}</strong>
            {hasJdAnalysis ? " and custom Job Description criteria." : "."}
          </p>
        </div>
      </div>

      {/* 4. Job Description Match Card (If JD was provided) */}
      {hasJdAnalysis && (
        <div className="jd-results-card">
          <div className="jd-results-header">
            <div className="jd-header-title">
              <span className="jd-icon">🎯</span>
              <div>
                <h3>Target Job Description Alignment</h3>
                <p>Benchmark against the specific job requirements provided</p>
              </div>
            </div>
            <div className="jd-score-pill">
              <span className="jd-score-val">{result.jd_score}%</span>
              <span className="jd-score-txt">JD Match</span>
            </div>
          </div>

          <div className="jd-details-grid">
            <div className="jd-detail-box matched">
              <h4>
                ✓ Matched JD Requirements ({result.jd_matched_skills?.length || 0})
              </h4>
              {result.jd_matched_skills && result.jd_matched_skills.length > 0 ? (
                <div className="tags-container">
                  {result.jd_matched_skills.map((skill) => (
                    <span key={skill} className="skill-tag matched">
                      ✓ {skill}
                    </span>
                  ))}
                </div>
              ) : (
                <p className="empty-text">No direct JD skills matched in resume.</p>
              )}
            </div>

            <div className="jd-detail-box missing">
              <h4>
                ✕ Missing JD Requirements ({result.jd_missing_skills?.length || 0})
              </h4>
              {result.jd_missing_skills && result.jd_missing_skills.length > 0 ? (
                <div className="tags-container">
                  {result.jd_missing_skills.map((skill) => (
                    <span key={skill} className="skill-tag missing">
                      ✕ {skill}
                    </span>
                  ))}
                </div>
              ) : (
                <p className="empty-text">All requirements from this JD were found in your resume!</p>
              )}
            </div>
          </div>
        </div>
      )}

      {/* 5. Clean 3-Box Skill Analysis (Matched, Missing, Irrelevant) */}
      <div className="skills-three-box-container">
        <div className="skills-three-box-grid">
          {/* Box 1: Matched / Verified Skills (Green) */}
          <div className="skill-column-box box-matched">
            <div className="box-header">
              <span className="box-icon-circle green">✓</span>
              <div className="box-header-text">
                <h4>Matched Skills</h4>
                <span className="box-sub-label">{displayRoleName}</span>
              </div>
              <span className="box-count-badge green">{matchedSkills.length}</span>
            </div>
            <div className="box-tags-area">
              {matchedSkills.length > 0 ? (
                matchedSkills.map((s) => (
                  <span key={s} className="skill-pill-item matched">
                    ✓ {s}
                  </span>
                ))
              ) : (
                <p className="empty-box-msg">No direct skills matched for this role.</p>
              )}
            </div>
          </div>

          {/* Box 2: Missing / Recommended Skills (Red) */}
          <div className="skill-column-box box-missing">
            <div className="box-header">
              <span className="box-icon-circle red">📈</span>
              <div className="box-header-text">
                <h4>Missing Skills</h4>
                <span className="box-sub-label">Recommended to Upskill</span>
              </div>
              <span className="box-count-badge red">{missingSkills.length}</span>
            </div>
            <div className="box-tags-area">
              {missingSkills.length > 0 ? (
                missingSkills.map((s) => (
                  <span key={s} className="skill-pill-item missing">
                    + {s}
                  </span>
                ))
              ) : (
                <p className="empty-box-msg">All core requirements met!</p>
              )}
            </div>
          </div>

          {/* Box 3: Out-of-Scope / Not Needed for this Role (Neutral) */}
          <div className="skill-column-box box-irrelevant">
            <div className="box-header">
              <span className="box-icon-circle neutral">ℹ️</span>
              <div className="box-header-text">
                <h4>Not Needed for Role</h4>
                <span className="box-sub-label">Out of Scope</span>
              </div>
              <span className="box-count-badge neutral">{irrelevantSkills.length}</span>
            </div>
            <p className="box-irrelevant-hint">Found in resume, but not required for this role:</p>
            <div className="box-tags-area">
              {irrelevantSkills.length > 0 ? (
                irrelevantSkills.map((s) => (
                  <span key={s} className="skill-pill-item irrelevant">
                    — {s}
                  </span>
                ))
              ) : (
                <p className="empty-box-msg">No out-of-scope skills detected.</p>
              )}
            </div>
          </div>
        </div>
      </div>

      {/* 6. AI Recruiter Analysis & Summary */}
      {aiInsights && (
        <div className="ai-insights-box">
          <div className="ai-insights-header">
            <span className="ai-sparkle">🧠</span>
            <strong>AI Recruiter Analysis for {displayRoleName}</strong>
          </div>
          <p className="ai-insights-text">{aiInsights}</p>
        </div>
      )}

      {/* 7. AI Auto-Learning Discovery Notification */}
      {newlyLearned.length > 0 && (
        <div className="ai-learned-alert">
          <span className="ai-learned-icon">🤖</span>
          <div>
            <strong>AI Auto-Learned {newlyLearned.length} New Skill(s):</strong>
            <div className="ai-learned-chips">
              {newlyLearned.map((s) => (
                <span key={s} className="learned-chip">
                  ✨ {s}
                </span>
              ))}
            </div>
            <span className="ai-learned-subtext">
              These newly discovered technical terms have been permanently indexed into the AI Knowledge Base!
            </span>
          </div>
        </div>
      )}
    </div>
  );
}

export default Result;
