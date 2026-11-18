import re
from .models import Skill, AIEngineStats
from .skills_data import INITIAL_SKILLS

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
                frequency_count=10 # Base seed weight
            )
            for item in INITIAL_SKILLS
        ]
        Skill.objects.bulk_create(skill_objects, ignore_conflicts=True)

    # Initialize stats if not present
    stats, _ = AIEngineStats.objects.get_or_create(id=1)
    stats.total_skills_known = Skill.objects.count()
    stats.auto_learned_skills_count = Skill.objects.filter(is_ai_learned=True).count()
    stats.save()


def discover_and_learn_new_skills(raw_text, domain="IT"):
    """
    Self-Learning AI Subsystem:
    Scans candidate resume for newly emerging technical keywords, libraries, and frameworks.
    Learns and indexes them into the database automatically.
    """
    # Look for technical skills sections or lists (e.g., "Skills: Python, Prisma, Docker, Vite")
    pattern = r'(?:skills|technologies|tech stack|tools|frameworks|libraries|competencies|proficient with|knowledge of)[:\s\-]+([^\n\r\.\;]{10,250})'
    matches = re.findall(pattern, raw_text, re.IGNORECASE)

    extracted_tokens = []
    for match in matches:
        # Split by commas, slashes, pipes, bullets
        tokens = re.split(r'[,\|\•\/\;\(\)]', match)
        for token in tokens:
            cleaned = token.strip().lower()
            # Clean non-alphanumeric except common tech symbols (+, #, ., -)
            cleaned = re.sub(r'[^a-zA-Z0-9\+\#\.\- ]', '', cleaned).strip()
            if 2 <= len(cleaned) <= 30 and cleaned not in STOP_WORDS and not cleaned.isdigit():
                extracted_tokens.append(cleaned)

    # If any token is recognized as a clean new tech keyword (not yet in DB)
    newly_learned = []
    for token in set(extracted_tokens):
        # Check if already exists
        existing = Skill.objects.filter(name=token).first()
        if existing:
            existing.frequency_count += 1
            existing.save(update_fields=['frequency_count', 'last_seen'])
        else:
            # High-confidence tech heuristic: must contain recognizable tech suffix or appear clean
            if re.match(r'^[a-zA-Z0-9\+\#\.\-]+( [a-zA-Z0-9\+\#\.\-]+)?$', token):
                new_skill = Skill.objects.create(
                    name=token,
                    category="AI Discovered & Learned",
                    domain=domain,
                    weight=1.0,
                    is_ai_learned=True,
                    frequency_count=1
                )
                newly_learned.append(token)

    return newly_learned


def evaluate_resume(raw_text, job_type="IT"):
    """
    Comprehensive skill matching, AI auto-learning, and multi-pillar eligibility evaluation.
    """
    seed_skills_if_empty()

    normalized_domain = "IT" if str(job_type).strip().upper() in ["IT", "SOFTWARE", "TECH"] else "NON_IT"
    text_lower = raw_text.lower()

    # Step 1: Self-Learning Discovery
    newly_discovered = discover_and_learn_new_skills(raw_text, domain=normalized_domain)

    # Step 2: Fetch all known skills in this domain
    all_domain_skills = Skill.objects.filter(domain=normalized_domain)

    matched_skills = []
    missing_key_skills = []
    category_breakdown = {}

    for skill_obj in all_domain_skills:
        skill_name = skill_obj.name.lower()
        # Safe word-boundary regex
        regex_pattern = rf"(?<![a-zA-Z0-9_]){re.escape(skill_name)}(?![a-zA-Z0-9_])"

        if re.search(regex_pattern, text_lower):
            matched_skills.append(skill_name)
            # Increment frequency (AI learning popularity)
            Skill.objects.filter(id=skill_obj.id).update(frequency_count=skill_obj.frequency_count + 1)

            # Add to category breakdown
            cat = skill_obj.category
            if cat not in category_breakdown:
                category_breakdown[cat] = []
            category_breakdown[cat].append(skill_name)
        else:
            # Highlight high-weight skills that are missing
            if skill_obj.weight >= 1.1 and not skill_obj.is_ai_learned:
                missing_key_skills.append(skill_name)

    # Step 3: Multi-Pillar Eligibility Scoring (Holistic Software Evaluation)
    if normalized_domain == "IT":
        # 5 Core Pillars of Software Engineering
        pillars = {
            "Languages": [s.name for s in all_domain_skills if s.category == "Programming Languages"],
            "Frameworks": [s.name for s in all_domain_skills if "Framework" in s.category or "Web" in s.category],
            "Databases": [s.name for s in all_domain_skills if "Database" in s.category],
            "Cloud & DevOps": [s.name for s in all_domain_skills if "Cloud" in s.category or "DevOps" in s.category],
            "Core CS & Architecture": [s.name for s in all_domain_skills if "Architecture" in s.category or "Core" in s.category or "AI" in s.category]
        }

        active_pillars = 0
        for pillar_name, pillar_skills in pillars.items():
            if any(skill in matched_skills for skill in pillar_skills):
                active_pillars += 1

        # Pillar Score (Max 70 points for breadth across 5 pillars, 14 pts each)
        pillar_score = (active_pillars / 5.0) * 70.0

        # Depth Score (Max 30 points based on total relevant skills found)
        # 10+ matching skills = full depth marks
        depth_score = min(len(matched_skills) / 10.0, 1.0) * 30.0

        total_score = round(min(pillar_score + depth_score, 100.0), 1)

        # Eligibility Verdict
        if total_score >= 75:
            eligibility_status = "Highly Eligible (Production Ready)"
            insights = (
                f"Candidate exhibits strong full-stack capability with {len(matched_skills)} verified IT skills "
                f"across {active_pillars} software engineering pillars. Recommended for mid/senior developer roles."
            )
        elif total_score >= 50:
            eligibility_status = "Eligible for Software Roles"
            insights = (
                f"Candidate possesses solid core technical skills ({len(matched_skills)} matched across {active_pillars} pillars). "
                f"Suitable for junior to mid-level software engineering positions."
            )
        elif total_score >= 30:
            eligibility_status = "Partially Eligible (Needs Upskilling)"
            missing_pillars = [p for p, s_list in pillars.items() if not any(s in matched_skills for s in s_list)]
            insights = (
                f"Candidate has introductory technical knowledge but lacks production depth. "
                f"Missing foundational pillars: {', '.join(missing_pillars[:2])}. Recommend targeted upskilling."
            )
        else:
            eligibility_status = "Not Eligible for IT Roles"
            insights = (
                "Insufficient software engineering competencies detected. Candidate does not meet the baseline "
                "prerequisites for core IT programming roles at this stage."
            )

    else:
        # Non-IT Domain Evaluation
        total_non_it = all_domain_skills.count()
        match_count = len(matched_skills)
        total_score = round(min((match_count / max(total_non_it * 0.35, 1)) * 100.0, 100.0), 1)

        if total_score >= 70:
            eligibility_status = "Highly Eligible (Domain Specialist)"
            insights = f"Candidate displays comprehensive background with {match_count} key business/operational skills."
        elif total_score >= 45:
            eligibility_status = "Eligible for Corporate Roles"
            insights = f"Candidate matches key standard operational requirements with {match_count} verified domain skills."
        else:
            eligibility_status = "Requires Skill Enhancement"
            insights = "Limited domain-specific certifications or competencies found. Further skill development advised."

    # Update AI stats
    stats, _ = AIEngineStats.objects.get_or_create(id=1)
    stats.total_resumes_analyzed += 1
    stats.total_skills_known = Skill.objects.count()
    stats.auto_learned_skills_count = Skill.objects.filter(is_ai_learned=True).count()
    stats.save()

    return {
        "score": total_score,
        "eligibility_status": eligibility_status,
        "matched_skills": matched_skills,
        "missing_skills": missing_key_skills[:12], # Most important missing ones
        "category_breakdown": category_breakdown,
        "ai_insights": insights,
        "newly_discovered_skills": newly_discovered,
        "total_skills_known": stats.total_skills_known,
        "ai_learned_count": stats.auto_learned_skills_count,
        "total_resumes_trained": stats.total_resumes_analyzed
    }
