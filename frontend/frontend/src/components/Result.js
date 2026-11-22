import React from "react";

function Result({ result }) {
  if (!result) return null;

  const candidateName = result.candidate_name || "Candidate";
  const displayRoleName = result.role_name || "Software Engineer";
  const score = result.score ?? 0;
  const status = result.eligibility_status || (score >= 70 ? "Eligible" : "Needs Upskilling");
  const aiInsights = result.ai_insights;
  const matchedSkills = result.matched_skills || [];
  const missingSkills = result.missing_skills || [];
  const irrelevantSkills = result.irrelevant_skills || [];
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

  return (
    <div className="result-card">
      {/* 1. Corporate & Premium Candidate Greeting Banner */}
      <div className="candidate-greeting-banner">
        <div className="banner-glow-orb"></div>

        <div className="greeting-left">
          <div className="greeting-tag-wrapper">
            <span className="greeting-tag">
              <span className="tag-sparkle">✨</span>
              <span>AI Executive Screening Report</span>
            </span>
          </div>

          <h2 className="greeting-headline">
            <span className="greeting-hi-text">Hiii</span>{" "}
            <span className="greeting-name">{candidateName}</span>
            <span className="greeting-punct">,</span>{" "}
            <span className="greeting-middle-text">your</span>{" "}
            <span className="greeting-role-badge">{displayRoleName}</span>{" "}
            <span className="greeting-end-text">Resume Score</span>
          </h2>

          <div className="greeting-meta-row">
            <span className="greeting-meta-item">
              <span className="meta-icon">📄</span> {result.file_name || "Resume"}
            </span>
            <span className="greeting-meta-sep">•</span>
            <span className="greeting-meta-item">
              <span className="meta-icon">🌐</span>{" "}
              {result.job_type === "Job Description" ? "Job Description Track" : `${result.job_type} Track`}
            </span>
            <span className="greeting-meta-sep">•</span>
            <span className="greeting-meta-item">
              <span className="meta-icon">🎯</span> {displayRoleName}
            </span>
          </div>
        </div>

        <div className={`score-badge ${statusClass}`}>
          <div className="score-badge-content">
            <span className="score-num">{score}%</span>
            <span className="score-label">MATCH SCORE</span>
          </div>
        </div>
      </div>

      {/* 2. Main Eligibility Verdict Banner */}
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

      {/* 3. Job Description Match Card (If JD was provided) */}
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

      {/* 4. Clean 3-Box Skill Analysis (Matched, Missing, Irrelevant) */}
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
    </div>
  );
}

export default Result;
