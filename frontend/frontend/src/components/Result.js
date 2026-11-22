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
      missing_skills: result.missing_skills || [],
    };

  const displayRoleName = currentRoleData.role_name || result.role_name || "Software Engineer";
  const score = currentRoleData.score ?? result.score ?? 0;
  const status = currentRoleData.eligibility_status || result.eligibility_status || (score >= 70 ? "Eligible" : "Needs Upskilling");
  const aiInsights = currentRoleData.ai_insights || result.ai_insights;
  const missingSkills = currentRoleData.missing_skills || result.missing_skills || [];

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

  const categoryBreakdown = result.category_breakdown || {};
  const hasCategories = Object.keys(categoryBreakdown).length > 0;
  const newlyLearned = result.newly_discovered_skills || [];

  const hasJdAnalysis =
    result.jd_score !== null &&
    result.jd_score !== undefined &&
    result.job_description &&
    result.job_description.trim().length > 0;

  const rolesAvailable = Object.keys(allRolesEvaluations);

  return (
    <div className="result-card">
      {/* 1. Personalized Candidate Greeting Banner */}
      <div className="candidate-greeting-banner">
        <div className="greeting-avatar">
          <span>👋</span>
        </div>
        <div className="greeting-text-area">
          <h2 className="greeting-title">
            Hiii <span className="highlight-candidate-name">{candidateName}</span>, your{" "}
            <span className="highlight-role-name">{displayRoleName}</span> Resume Score
          </h2>
          <p className="greeting-subtitle">
            📄 <strong>{result.file_name || "Resume"}</strong> • Domain: <strong>{result.job_type}</strong> • Target Role: <strong>{displayRoleName}</strong>
          </p>
        </div>
        <div className={`score-badge ${statusClass}`}>
          <span className="score-num">{score}%</span>
          <span className="score-label">Match Score</span>
        </div>
      </div>

      {/* 2. Interactive Role Switcher Options Bar */}
      {rolesAvailable.length > 1 && (
        <div className="role-switcher-card">
          <div className="role-switcher-header">
            <span className="switcher-icon">🎯</span>
            <strong>Compare Match Across Different Roles:</strong>
            <span className="switcher-hint">(Click any role below to view instant score & analysis)</span>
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
            Evaluated against benchmarks for <strong>{displayRoleName}</strong>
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
                <h3>Job Description (JD) Alignment</h3>
                <p>Specific benchmark against the job requirements you pasted</p>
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
                <p className="empty-text">Great job! All JD skills were found in your resume.</p>
              )}
            </div>
          </div>
        </div>
      )}

      {/* 5. AI Recruiter Analysis & Summary */}
      {aiInsights && (
        <div className="ai-insights-box">
          <div className="ai-insights-header">
            <span className="ai-sparkle">🧠</span>
            <strong>AI Recruiter Analysis for {displayRoleName}</strong>
          </div>
          <p className="ai-insights-text">{aiInsights}</p>
        </div>
      )}

      {/* 6. AI Auto-Learning Discovery Notification */}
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

      {/* 7. Categorized Skills Breakdown */}
      {hasCategories ? (
        <div className="categories-section">
          <h3>
            <span className="section-icon">📂</span> Verified Skills by Category ({result.matched_skills?.length || 0})
          </h3>
          <div className="category-cards-grid">
            {Object.entries(categoryBreakdown).map(([category, skills]) => (
              <div key={category} className="category-card">
                <div className="category-title">
                  <strong>{category}</strong>
                  <span className="cat-count">{skills.length}</span>
                </div>
                <div className="tags-container">
                  {skills.map((skill) => (
                    <span key={skill} className="skill-tag matched">
                      ✓ {skill}
                    </span>
                  ))}
                </div>
              </div>
            ))}
          </div>
        </div>
      ) : (
        <div className="skills-column">
          <h3>
            <span className="icon success">✓</span> Matched Skills ({result.matched_skills?.length || 0})
          </h3>
          {result.matched_skills && result.matched_skills.length > 0 ? (
            <div className="tags-container">
              {result.matched_skills.map((skill) => (
                <span key={skill} className="skill-tag matched">
                  ✓ {skill}
                </span>
              ))}
            </div>
          ) : (
            <p className="empty-text">No industry-specific skills were detected in this resume.</p>
          )}
        </div>
      )}

      {/* 8. Missing Skills / Upskilling Recommendations for this role */}
      {missingSkills && missingSkills.length > 0 && (
        <div className="missing-skills-section">
          <h3>
            <span className="icon missing">📈</span> Recommended Skills to Add / Upskill for {displayRoleName} ({missingSkills.length})
          </h3>
          <p className="upskill-hint">
            Learning these role-specific competencies will significantly enhance the candidate's hiring potential:
          </p>
          <div className="tags-container">
            {missingSkills.map((skill) => (
              <span key={skill} className="skill-tag missing">
                + {skill}
              </span>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

export default Result;
