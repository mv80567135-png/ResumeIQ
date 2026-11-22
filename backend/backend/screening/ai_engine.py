import re
from .models import Skill, AIEngineStats
from .skills_data import INITIAL_SKILLS, JOB_ROLES

STOP_WORDS = {
    "and", "the", "with", "for", "from", "using", "project", "developed", "experience",
    "working", "skills", "technologies", "tools", "years", "knowledge", "proficient",
    "good", "strong", "system", "responsible", "created", "built", "managed", "implemented",
    "software", "engineer", "developer", "resume", "summary", "education", "experience",
    "university", "college", "degree", "bachelor", "master", "course", "certified",
    "contact", "phone", "email", "address", "india", "date", "year", "name", "about"
}


def seed_skills_if_empty():
    """
    Ensure the Skill table is populated with initial skill data.
    """
    if Skill.objects.count() == 0:
        skill_objects = [
            Skill(
                name=item["name"].lower().strip(),
                category=item["category"],
                domain=item["domain"],
                weight=item.get("weight", 1.0),
                is_ai_learned=False,
                frequency_count=10
            )
            for item in INITIAL_SKILLS
        ]
        Skill.objects.bulk_create(skill_objects, ignore_conflicts=True)

    stats, _ = AIEngineStats.objects.get_or_create(id=1)
    stats.total_skills_known = Skill.objects.count()
    stats.auto_learned_skills_count = Skill.objects.filter(is_ai_learned=True).count()
    stats.save()


def extract_candidate_name(raw_text, file_name=""):
    """
    Intelligently extracts the candidate's full name from resume text or filename.
    Handles explicit labels ('Name: Kishore Kumar'), capitalized header lines,
    and falls back to sanitizing the filename (e.g. 'Muralitharan_Resume_.pdf' -> 'Muralitharan').
    """
    if raw_text:
        label_match = re.search(
            r'(?:candidate\s+name|full\s+name|name)\s*[:\-]\s*([A-Za-z\s\.\']{2,40})',
            raw_text,
            re.IGNORECASE
        )
        if label_match:
            candidate = " ".join(label_match.group(1).split())
            if len(candidate) >= 2 and not any(kw in candidate.lower() for kw in ['resume', 'cv', 'curriculum', 'page', 'profile']):
                return candidate.title()

        lines = [line.strip() for line in raw_text.splitlines() if line.strip()]
        ignore_keywords = {
            'resume', 'curriculum', 'vitae', 'cv', 'profile', 'summary', 'bio', 'biodata',
            'contact', 'phone', 'email', 'address', 'page', 'portfolio', 'github', 'linkedin',
            'experience', 'education', 'skills', 'objective', 'personal', 'projects', 'details',
            'career', 'developer', 'engineer', 'analyst', 'manager'
        }

        for line in lines[:8]:
            if '@' in line or 'http' in line or 'www.' in line or re.search(r'\d{5,}', line):
                continue
            cleaned = re.sub(r'[^a-zA-Z\s\.\']', '', line).strip()
            words = cleaned.split()
            if 1 <= len(words) <= 4:
                lower_words = [w.lower() for w in words]
                if any(kw in lower_words for kw in ignore_keywords):
                    continue
                if all(len(w) >= 2 for w in words) and 3 <= len(cleaned) <= 35:
                    return " ".join(words).title()

    if file_name:
        base_name = re.sub(r'\.(pdf|docx|txt|doc)$', '', file_name, flags=re.IGNORECASE)
        base_name = re.sub(r'[_+\-\.]', ' ', base_name)
        parts = [
            p for p in base_name.split()
            if p.lower() not in ['resume', 'cv', 'final', 'updated', 'latest', 'v1', 'v2', 'v3', 'draft', 'doc', 'pdf', 'new']
            and not p.isdigit()
        ]
        if parts:
            return " ".join(parts).title()

    return "Candidate"


def discover_and_learn_new_skills(raw_text, domain="IT"):
    """
    Self-Learning AI Subsystem:
    Scans text (resume or JD) for newly emerging technical keywords and libraries.
    Automatically indexes them into the database so the AI grows smarter with every run.
    """
    pattern = r'(?:skills|technologies|tech stack|tools|frameworks|libraries|competencies|proficient with|knowledge of|requirements)[:\s\-]+([^\n\r\.\;]{10,250})'
    matches = re.findall(pattern, raw_text, re.IGNORECASE)

    extracted_tokens = []
    for match in matches:
        tokens = re.split(r'[,\|\•\/\;\(\)]', match)
        for token in tokens:
            cleaned = token.strip().lower()
            cleaned = re.sub(r'[^a-zA-Z0-9\+\#\.\- ]', '', cleaned).strip()
            if 2 <= len(cleaned) <= 30 and cleaned not in STOP_WORDS and not cleaned.isdigit():
                extracted_tokens.append(cleaned)

    newly_learned = []
    for token in set(extracted_tokens):
        existing = Skill.objects.filter(name=token).first()
        if existing:
            existing.frequency_count += 1
            existing.save(update_fields=['frequency_count', 'last_seen'])
        else:
            if re.match(r'^[a-zA-Z0-9\+\#\.\-]+( [a-zA-Z0-9\+\#\.\-]+)?$', token):
                Skill.objects.create(
                    name=token,
                    category="AI Discovered & Learned",
                    domain=domain,
                    weight=1.0,
                    is_ai_learned=True,
                    frequency_count=1
                )
                newly_learned.append(token)

    return newly_learned


def get_role_definition(job_type, role_identifier=""):
    """
    Finds the matching role definition from JOB_ROLES by ID or name.
    """
    normalized_domain = "IT" if str(job_type).strip().upper() in ["IT", "SOFTWARE", "TECH"] else "NON_IT"
    roles_list = JOB_ROLES.get(normalized_domain, JOB_ROLES["IT"])

    if role_identifier:
        clean_target = str(role_identifier).strip().lower()
        for r in roles_list:
            if r["id"].lower() == clean_target or r["name"].lower() == clean_target:
                return r

    return roles_list[0]


def compute_single_role_evaluation(r, normalized_domain, matched_skills, all_resume_skills=None, has_jd=False, jd_score=None, jd_matched_skills=None, jd_missing_skills=None, candidate_name="Candidate"):
    """
    Evaluates candidate matched skills against a single role definition.
    Identifies relevant skills, missing skills, and out-of-scope/irrelevant skills.
    """
    r_name = r["name"]
    role_primary = [s.lower() for s in r.get("primary_skills", [])]
    role_secondary = [s.lower() for s in r.get("secondary_skills", [])]
    role_all_desired = set(role_primary + role_secondary)

    role_primary_matched = [s for s in role_primary if s in matched_skills]
    role_secondary_matched = [s for s in role_secondary if s in matched_skills]
    role_primary_missing = [s for s in role_primary if s not in matched_skills]
    role_secondary_missing = [s for s in role_secondary if s not in matched_skills]

    # Calculate Role Score
    if normalized_domain == "IT":
        primary_ratio = len(role_primary_matched) / max(len(role_primary) * 0.65, 1)
        primary_pts = min(primary_ratio * 60.0, 60.0)

        sec_ratio = len(role_secondary_matched) / max(len(role_secondary) * 0.5, 1)
        sec_pts = min(sec_ratio * 25.0, 25.0)

        fundamentals = ['git', 'github', 'docker', 'unit testing', 'sql', 'rest api', 'linux']
        found_fund = sum(1 for f in fundamentals if f in matched_skills)
        fund_pts = min(found_fund * 3.0, 15.0)

        role_benchmark_score = round(min(primary_pts + sec_pts + fund_pts, 100.0), 1)
    else:
        primary_ratio = len(role_primary_matched) / max(len(role_primary) * 0.6, 1)
        primary_pts = min(primary_ratio * 70.0, 70.0)

        sec_ratio = len(role_secondary_matched) / max(len(role_secondary) * 0.5, 1)
        sec_pts = min(sec_ratio * 30.0, 30.0)

        role_benchmark_score = round(min(primary_pts + sec_pts, 100.0), 1)

    if has_jd and jd_score is not None:
        final_score = round((0.60 * jd_score) + (0.40 * role_benchmark_score), 1)
    else:
        final_score = role_benchmark_score

    final_score = max(0.0, min(100.0, final_score))

    # Relevant matched skills for this specific role
    role_matched = [s for s in matched_skills if s in role_all_desired]
    if len(role_matched) < 3:
        role_matched = matched_skills  # fallback to all domain matched

    # Missing skills for this specific role
    combined_missing = []
    if has_jd and jd_missing_skills:
        combined_missing.extend(jd_missing_skills[:5])
    for s in role_primary_missing:
        if s not in combined_missing:
            combined_missing.append(s)
    for s in role_secondary_missing:
        if s not in combined_missing and len(combined_missing) < 10:
            combined_missing.append(s)

    # Irrelevant / Out-of-Scope skills for this role:
    # Skills detected in resume that do NOT belong to this role's domain or requirements
    all_found = all_resume_skills or matched_skills
    irrelevant = []
    for s in all_found:
        if s not in role_all_desired:
            irrelevant.append(s)

    if final_score >= 80:
        eligibility_status = f"Highly Eligible ({r_name})"
        insights = (
            f"Hiii {candidate_name}! Your profile shows outstanding readiness for the {r_name} position "
            f"with a {final_score}% match score. Verified core competencies across primary role skills."
        )
    elif final_score >= 60:
        eligibility_status = f"Eligible for {r_name}"
        gap_note = f" Upskilling in {', '.join(combined_missing[:2])} will elevate your ranking." if combined_missing else ""
        insights = (
            f"Hiii {candidate_name}! Good foundational match ({final_score}%) for {r_name}.{gap_note}"
        )
    elif final_score >= 40:
        eligibility_status = "Partially Eligible (Needs Upskilling)"
        missing_preview = ", ".join(combined_missing[:3]) if combined_missing else "critical technologies"
        insights = (
            f"Hiii {candidate_name}! Your resume achieves a {final_score}% match for {r_name}. "
            f"To meet industry benchmarks, focus on acquiring: {missing_preview}."
        )
    else:
        eligibility_status = f"Not Eligible for {r_name}"
        insights = (
            f"Hiii {candidate_name}! Limited alignment ({final_score}%) for the {r_name} position. "
            f"Candidate profile currently lacks required core skills."
        )

    if has_jd and jd_score is not None:
        insights += f" [Job Description Alignment: {jd_score}% (Matched {len(jd_matched_skills or [])}/{len(jd_matched_skills or []) + len(jd_missing_skills or [])} required skills)]."

    return {
        "role_name": r_name,
        "score": final_score,
        "eligibility_status": eligibility_status,
        "ai_insights": insights,
        "matched_skills": role_matched,
        "missing_skills": combined_missing[:10],
        "irrelevant_skills": irrelevant[:10],
    }


def evaluate_resume(raw_text, job_type="IT", role_name="", job_description="", file_name=""):
    """
    Multi-Dimensional Intelligent Candidate Evaluation:
    Evaluates candidate against selected Role or direct Job Description ('JD').
    Identifies:
      1. Matched / Verified Skills
      2. Missing / Upskilling Skills
      3. Irrelevant / Out-of-Scope Skills
    """
    seed_skills_if_empty()

    text_lower = raw_text.lower()
    candidate_name = extract_candidate_name(raw_text, file_name=file_name)

    is_jd_mode = str(job_type).strip().upper() in ["JD", "JOB_DESCRIPTION"]
    normalized_domain = "IT" if str(job_type).strip().upper() in ["IT", "SOFTWARE", "TECH"] else "NON_IT"

    # Always scan across ALL skills in database to detect both relevant and irrelevant cross-domain skills!
    all_known_skills = list(Skill.objects.all())

    # Self-learning discovery from Resume
    newly_discovered_resume = discover_and_learn_new_skills(raw_text, domain=normalized_domain)

    # Match all skills from resume
    all_matched_resume_skills = []
    domain_matched_skills = []
    other_domain_skills = []
    category_breakdown = {}

    for skill_obj in all_known_skills:
        skill_name = skill_obj.name.lower()
        regex_pattern = rf"(?<![a-zA-Z0-9_]){re.escape(skill_name)}(?![a-zA-Z0-9_])"

        if re.search(regex_pattern, text_lower):
            all_matched_resume_skills.append(skill_name)
            Skill.objects.filter(id=skill_obj.id).update(frequency_count=skill_obj.frequency_count + 1)

            if skill_obj.domain == normalized_domain:
                domain_matched_skills.append(skill_name)
                cat = skill_obj.category
                if cat not in category_breakdown:
                    category_breakdown[cat] = []
                category_breakdown[cat].append(skill_name)
            else:
                other_domain_skills.append(skill_name)

    # Process Job Description (JD)
    jd_score = None
    jd_matched_skills = []
    jd_missing_skills = []
    newly_discovered_jd = []

    has_jd = bool(job_description and len(job_description.strip()) >= 15)

    if has_jd:
        jd_text_lower = job_description.lower()
        newly_discovered_jd = discover_and_learn_new_skills(job_description, domain=normalized_domain)

        jd_required_skills = []
        for skill_obj in Skill.objects.all():
            s_name = skill_obj.name.lower()
            regex_pat = rf"(?<![a-zA-Z0-9_]){re.escape(s_name)}(?![a-zA-Z0-9_])"
            if re.search(regex_pat, jd_text_lower):
                if s_name not in jd_required_skills:
                    jd_required_skills.append(s_name)

        if jd_required_skills:
            jd_matched_skills = [s for s in jd_required_skills if s in all_matched_resume_skills]
            jd_missing_skills = [s for s in jd_required_skills if s not in all_matched_resume_skills]
            jd_score = round((len(jd_matched_skills) / len(jd_required_skills)) * 100.0, 1)

    # Direct Job Description Mode
    if is_jd_mode:
        resolved_role_name = "Job Description Match"
        if has_jd and jd_score is not None:
            final_score = jd_score
            matched_skills_final = jd_matched_skills
            missing_skills_final = jd_missing_skills[:10]
            # Irrelevant: resume skills not asked in JD
            irrelevant_skills_final = [s for s in all_matched_resume_skills if s not in jd_matched_skills][:10]

            if final_score >= 80:
                eligibility_status = "Highly Eligible (JD Match)"
                insights = (
                    f"Hiii {candidate_name}! Outstanding match ({final_score}%) against the provided Job Description. "
                    f"Your resume demonstrates {len(jd_matched_skills)} of {len(jd_matched_skills) + len(jd_missing_skills)} required technical competencies."
                )
            elif final_score >= 60:
                eligibility_status = "Eligible for Position"
                missing_prev = ", ".join(jd_missing_skills[:2]) if jd_missing_skills else ""
                insights = (
                    f"Hiii {candidate_name}! Good foundational match ({final_score}%) for this Job Description. "
                    f"Key missing skills to bridge: {missing_prev}."
                )
            elif final_score >= 40:
                eligibility_status = "Partially Eligible (Upskilling Needed)"
                missing_prev = ", ".join(jd_missing_skills[:3]) if jd_missing_skills else ""
                insights = (
                    f"Hiii {candidate_name}! Moderate alignment ({final_score}%) with the Job Description. "
                    f"Consider building experience in: {missing_prev}."
                )
            else:
                eligibility_status = "Significant Skill Gaps"
                insights = (
                    f"Hiii {candidate_name}! Low match ({final_score}%) with the specified Job Description requirements. "
                    f"Substantial skill additions needed."
                )
        else:
            final_score = 50.0
            matched_skills_final = all_matched_resume_skills[:10]
            missing_skills_final = []
            irrelevant_skills_final = []
            eligibility_status = "Review Required"
            insights = f"Hiii {candidate_name}! No specific requirements could be parsed from the provided text."

        all_roles_evaluations = {}

    else:
        # Standard Role Benchmark (IT or Non-IT)
        role = get_role_definition(normalized_domain, role_name)
        resolved_role_name = role["name"]

        all_roles_evaluations = {}
        domain_roles = JOB_ROLES.get(normalized_domain, JOB_ROLES["IT"])
        for r in domain_roles:
            single_eval = compute_single_role_evaluation(
                r=r,
                normalized_domain=normalized_domain,
                matched_skills=domain_matched_skills,
                all_resume_skills=all_matched_resume_skills,
                has_jd=has_jd,
                jd_score=jd_score,
                jd_matched_skills=jd_matched_skills,
                jd_missing_skills=jd_missing_skills,
                candidate_name=candidate_name
            )
            all_roles_evaluations[r["name"]] = single_eval

        active_eval = all_roles_evaluations.get(resolved_role_name, list(all_roles_evaluations.values())[0])
        final_score = active_eval["score"]
        eligibility_status = active_eval["eligibility_status"]
        insights = active_eval["ai_insights"]
        matched_skills_final = active_eval["matched_skills"]
        missing_skills_final = active_eval["missing_skills"]

        # Irrelevant skills: Cross-domain skills (e.g. Non-IT skills in IT resume) + out of scope skills
        irrelevant_candidates = other_domain_skills + [s for s in active_eval.get("irrelevant_skills", []) if s not in other_domain_skills]
        irrelevant_skills_final = irrelevant_candidates[:12]

    # Update AI Engine Stats
    stats, _ = AIEngineStats.objects.get_or_create(id=1)
    stats.total_resumes_analyzed += 1
    if has_jd:
        stats.total_jds_learned += 1
    stats.total_skills_known = Skill.objects.count()
    stats.auto_learned_skills_count = Skill.objects.filter(is_ai_learned=True).count()
    stats.save()

    return {
        "candidate_name": candidate_name,
        "role_name": resolved_role_name,
        "score": final_score,
        "eligibility_status": eligibility_status,
        "matched_skills": matched_skills_final,
        "missing_skills": missing_skills_final,
        "irrelevant_skills": irrelevant_skills_final,
        "category_breakdown": category_breakdown,
        "ai_insights": insights,
        "job_description": job_description if has_jd else "",
        "jd_score": jd_score,
        "jd_matched_skills": jd_matched_skills,
        "jd_missing_skills": jd_missing_skills,
        "all_roles_evaluations": all_roles_evaluations,
        "newly_discovered_skills": list(set(newly_discovered_resume + newly_discovered_jd)),
        "total_skills_known": stats.total_skills_known,
        "ai_learned_count": stats.auto_learned_skills_count,
        "total_resumes_trained": stats.total_resumes_analyzed,
        "total_jds_learned": stats.total_jds_learned
    }
