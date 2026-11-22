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
                frequency_count=10
            )
            for item in INITIAL_SKILLS
        ]
        Skill.objects.bulk_create(skill_objects, ignore_conflicts=True)

    stats, _ = AIEngineStats.objects.get_or_create(id=1)
    stats.total_skills_known = Skill.objects.count()
    stats.auto_learned_skills_count = Skill.objects.filter(is_ai_learned=True).count()
    stats.save()


def discover_and_learn_new_skills(raw_text, domain="IT"):
    """
    Self-Learning AI Subsystem:
    Scans candidate resume for newly emerging technical keywords and libraries.
    Automatically indexes them into the database.
    """
    pattern = r'(?:skills|technologies|tech stack|tools|frameworks|libraries|competencies|proficient with|knowledge of)[:\s\-]+([^\n\r\.\;]{10,250})'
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


def evaluate_resume(raw_text, job_type="IT"):
    """
    Calibrated multi-pillar software evaluation.
    Properly penalizes missing software pillars so that candidates only get realistic,
    earned scores (e.g. 45-65% for entry/junior, 65-80% for mid-level, 80%+ for senior fullstack).
    """
    seed_skills_if_empty()

    normalized_domain = "IT" if str(job_type).strip().upper() in ["IT", "SOFTWARE", "TECH"] else "NON_IT"
    text_lower = raw_text.lower()

    # Step 1: Self-Learning Discovery
    newly_discovered = discover_and_learn_new_skills(raw_text, domain=normalized_domain)

    # Step 2: Fetch all known skills in this domain
    all_domain_skills = Skill.objects.filter(domain=normalized_domain)

    matched_skills = []
    category_breakdown = {}

    for skill_obj in all_domain_skills:
        skill_name = skill_obj.name.lower()
        regex_pattern = rf"(?<![a-zA-Z0-9_]){re.escape(skill_name)}(?![a-zA-Z0-9_])"

        if re.search(regex_pattern, text_lower):
            matched_skills.append(skill_name)
            Skill.objects.filter(id=skill_obj.id).update(frequency_count=skill_obj.frequency_count + 1)

            cat = skill_obj.category
            if cat not in category_breakdown:
                category_breakdown[cat] = []
            category_breakdown[cat].append(skill_name)

    # Step 3: Calibrated Scoring
    if normalized_domain == "IT":
        # Define the 5 Software Pillars and key skills
        pillar_definitions = {
            "Languages": {
                "max": 20,
                "skills": {'python', 'java', 'javascript', 'typescript', 'c++', 'c#', 'c', 'go', 'golang', 'rust', 'php', 'ruby', 'kotlin', 'swift', 'dart', 'scala'}
            },
            "Frameworks": {
                "max": 25,
                "skills": {'django', 'fastapi', 'flask', 'react', 'react.js', 'angular', 'vue.js', 'next.js', 'node.js', 'express.js', 'spring boot', 'spring', 'asp.net', '.net', 'laravel', 'flutter', 'react native'}
            },
            "Databases": {
                "max": 20,
                "skills": {'sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'sqlite', 'oracle', 'cassandra', 'dynamodb', 'elasticsearch'}
            },
            "Cloud & DevOps": {
                "max": 20,
                "skills": {'aws', 'amazon web services', 'azure', 'gcp', 'google cloud', 'docker', 'kubernetes', 'ci/cd', 'jenkins', 'github actions', 'linux', 'terraform', 'git', 'github', 'gitlab'}
            },
            "Architecture & CS": {
                "max": 15,
                "skills": {'rest api', 'microservices', 'graphql', 'system design', 'data structures', 'algorithms', 'unit testing', 'oop', 'object-oriented programming', 'kafka', 'websockets', 'agile', 'scrum'}
            }
        }

        # Calculate score per pillar
        earned_scores = {}
        missing_pillars = []
        missing_critical_skills = []

        # 1. Languages (Max 20)
        found_langs = [s for s in matched_skills if s in pillar_definitions["Languages"]["skills"]]
        if len(found_langs) >= 3:
            earned_scores["Languages"] = 20
        elif len(found_langs) == 2:
            earned_scores["Languages"] = 16
        elif len(found_langs) == 1:
            earned_scores["Languages"] = 10
        else:
            earned_scores["Languages"] = 0
            missing_pillars.append("Programming Languages")
            missing_critical_skills.extend(["python", "java", "javascript"])

        # 2. Frameworks (Max 25)
        found_fws = [s for s in matched_skills if s in pillar_definitions["Frameworks"]["skills"]]
        if len(found_fws) >= 3:
            earned_scores["Frameworks"] = 25
        elif len(found_fws) == 2:
            earned_scores["Frameworks"] = 19
        elif len(found_fws) == 1:
            earned_scores["Frameworks"] = 12
        else:
            earned_scores["Frameworks"] = 0
            missing_pillars.append("Web/Backend Frameworks")
            missing_critical_skills.extend(["react", "django", "node.js"])

        # 3. Databases (Max 20)
        found_dbs = [s for s in matched_skills if s in pillar_definitions["Databases"]["skills"]]
        # Bonus if both Relational (SQL/PostgreSQL/MySQL) and NoSQL/Cache (MongoDB/Redis) are present
        has_sql = any(s in found_dbs for s in ['sql', 'mysql', 'postgresql', 'sqlite', 'oracle'])
        has_nosql = any(s in found_dbs for s in ['mongodb', 'redis', 'cassandra', 'dynamodb'])

        if has_sql and has_nosql:
            earned_scores["Databases"] = min(15 + (len(found_dbs) * 2), 20)
        elif len(found_dbs) >= 2:
            earned_scores["Databases"] = 14
        elif len(found_dbs) == 1:
            earned_scores["Databases"] = 9
        else:
            earned_scores["Databases"] = 0
            missing_pillars.append("Databases")
            missing_critical_skills.extend(["postgresql", "mongodb", "redis"])

        # 4. Cloud & DevOps (Max 20)
        found_devops = [s for s in matched_skills if s in pillar_definitions["Cloud & DevOps"]["skills"]]
        has_cloud = any(s in found_devops for s in ['aws', 'amazon web services', 'azure', 'gcp', 'google cloud'])
        has_containers = any(s in found_devops for s in ['docker', 'kubernetes'])
        has_git = any(s in found_devops for s in ['git', 'github', 'gitlab'])

        devops_pts = 0
        if has_git:
            devops_pts += 5
        if has_containers:
            devops_pts += 8
        if has_cloud:
            devops_pts += 7
        if any(s in found_devops for s in ['ci/cd', 'jenkins', 'github actions', 'linux', 'terraform']):
            devops_pts = min(devops_pts + 3, 20)

        earned_scores["Cloud & DevOps"] = min(devops_pts, 20)
        if not has_containers:
            missing_critical_skills.append("docker")
        if not has_cloud:
            missing_critical_skills.append("aws")
        if devops_pts == 0:
            missing_pillars.append("Cloud & DevOps")

        # 5. Architecture, Testing & Core CS (Max 15)
        found_arch = [s for s in matched_skills if s in pillar_definitions["Architecture & CS"]["skills"]]
        arch_pts = 0
        if any(s in found_arch for s in ['rest api', 'microservices', 'graphql']):
            arch_pts += 6
        if any(s in found_arch for s in ['unit testing', 'tdd']):
            arch_pts += 5
        if any(s in found_arch for s in ['system design', 'data structures', 'algorithms']):
            arch_pts += 4
        if any(s in found_arch for s in ['kafka', 'websockets', 'agile', 'scrum', 'oop', 'object-oriented programming']):
            arch_pts = min(arch_pts + 3, 15)

        earned_scores["Architecture & CS"] = min(arch_pts, 15)
        if not any(s in found_arch for s in ['unit testing', 'tdd']):
            missing_critical_skills.append("unit testing")
        if not any(s in found_arch for s in ['system design', 'microservices']):
            missing_critical_skills.append("system design")
        if arch_pts == 0:
            missing_pillars.append("Architecture & Testing")

        # Total Score is the exact sum of all 5 pillars
        raw_total = sum(earned_scores.values())
        total_score = round(max(0.0, min(float(raw_total), 100.0)), 1)

        # Realistic Deductions & Explanations
        missing_skills_display = [s for s in missing_critical_skills if s not in matched_skills]

        # Eligibility Verdict & Intelligent AI Recruiter Insights
        if total_score >= 80:
            eligibility_status = "Highly Eligible (Production Ready)"
            insights = (
                f"Outstanding software engineering profile ({total_score}% match). Verified competencies across "
                f"languages, frameworks, databases, and modern cloud deployment. Production-ready for mid-to-senior roles."
            )
        elif total_score >= 60:
            eligibility_status = "Eligible for Software Roles"
            penalties = []
            if not has_containers:
                penalties.append("Docker/Containerization")
            if not has_cloud:
                penalties.append("AWS/Cloud Infrastructure")
            if not any(s in found_arch for s in ['unit testing']):
                penalties.append("Automated Testing")

            penalty_note = f" Missing {', '.join(penalties[:2])} reduced the overall score." if penalties else ""
            insights = (
                f"Good foundational software background ({total_score}% match). Eligible for Junior to Mid-level Developer positions.{penalty_note}"
            )
        elif total_score >= 35:
            eligibility_status = "Partially Eligible (Needs Upskilling)"
            missing_str = ", ".join(missing_pillars[:2]) if missing_pillars else "Cloud and Automated Testing"
            insights = (
                f"Candidate exhibits basic technical skills ({total_score}% match), but lacks key industry competencies. "
                f"Missing critical pillars: {missing_str}. Substantial upskilling needed before corporate interviews."
            )
        else:
            eligibility_status = "Not Eligible for Core IT Roles"
            insights = (
                f"Low technical readiness ({total_score}% match). Insufficient software development skills found. "
                f"Candidate must master a primary language (Python/Java), a framework (Django/React), and databases to qualify."
            )

    else:
        # Non-IT Domain Evaluation
        total_non_it = all_domain_skills.count()
        match_count = len(matched_skills)
        total_score = round(min((match_count / max(total_non_it * 0.35, 1)) * 100.0, 100.0), 1)
        missing_skills_display = [s.name for s in all_domain_skills if s.name not in matched_skills and s.weight >= 1.1][:10]

        if total_score >= 70:
            eligibility_status = "Highly Eligible (Domain Specialist)"
            insights = f"Candidate displays strong operational experience with {match_count} verified domain skills."
        elif total_score >= 45:
            eligibility_status = "Eligible for Corporate Roles"
            insights = f"Candidate matches standard operational requirements with {match_count} verified domain competencies."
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
        "missing_skills": missing_skills_display[:10],
        "category_breakdown": category_breakdown,
        "ai_insights": insights,
        "newly_discovered_skills": newly_discovered,
        "total_skills_known": stats.total_skills_known,
        "ai_learned_count": stats.auto_learned_skills_count,
        "total_resumes_trained": stats.total_resumes_analyzed
    }
