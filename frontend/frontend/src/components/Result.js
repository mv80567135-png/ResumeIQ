import React from "react";

function Result({ result }) {
  if (!result) return null;

  const score = result.score || 0;
  const status = result.eligibility_status || (score >= 70 ? "Eligible" : "Needs Upskilling");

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

  return (
    <div className="result-card">
      {/* Header with Title and Score */}
      <div className="result-header">
        <div>
          <h2>Evaluation & Eligibility Report</h2>
          <p className="file-info">
            📄 <strong>{result.file_name || "Candidate Resume"}</strong> • {result.job_type} Track
          </p>
        </div>
        <div className={`score-badge ${statusClass}`}>
          <span className="score-num">{score}%</span>
          <span className="score-label">Match Score</span>
        </div>
      </div>

      {/* Main Eligibility Verdict Banner */}
      <div className={`eligibility-banner ${statusClass}`}>
        <span className="verdict-icon">{statusIcon}</span>
        <div className="verdict-content">
          <h4>Eligibility Verdict: {status}</h4>
          <p className="verdict-desc">
            {result.job_type === "IT"
              ? "Evaluated across Core Programming, Frameworks, Databases, Cloud/DevOps & System Design."
              : "Evaluated across Business Operations, Accounting, Sales, and Productivity."}
          </p>
        </div>
      </div>

      {/* AI Recruiter Insights */}
      {result.ai_insights && (
        <div className="ai-insights-box">
          <div className="ai-insights-header">
            <span className="ai-sparkle">🧠</span>
            <strong>AI Recruiter Analysis & Summary</strong>
          </div>
          <p className="ai-insights-text">{result.ai_insights}</p>
        </div>
      )}

      {/* AI Auto-Learning Discovery Notification */}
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

      {/* Categorized Skills Breakdown */}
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

      {/* Missing Skills / Upskilling Recommendations */}
      {result.missing_skills && result.missing_skills.length > 0 && (
        <div className="missing-skills-section">
          <h3>
            <span className="icon missing">📈</span> Recommended Skills to Add / Upskill ({result.missing_skills.length})
          </h3>
          <p className="upskill-hint">
            Learning these in-demand competencies will significantly enhance the candidate's hiring potential:
          </p>
          <div className="tags-container">
            {result.missing_skills.map((skill) => (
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
