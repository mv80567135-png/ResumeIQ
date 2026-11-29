import re
import logging
from .models import Skill, AIEngineStats
from .skills_data import INITIAL_SKILLS, JOB_ROLES
from .llm_evaluator import evaluate_with_ai_platform

logger = logging.getLogger(__name__)

EXCLUDED_NON_SKILLS = {
    # Locations, cities, states, countries, work modes
    "chennai", "bangalore", "bengaluru", "hyderabad", "secunderabad", "pune", "mumbai", "bombay",
    "delhi", "new delhi", "ncr", "noida", "greater noida", "gurgaon", "gurugram", "kolkata", "calcutta",
    "coimbatore", "kochi", "cochin", "trivandrum", "thiruvananthapuram", "ahmedabad", "jaipur",
    "chandigarh", "indore", "madurai", "trichy", "tiruchirappalli", "salem", "tirunelveli", "erode",
    "vellore", "pondicherry", "puducherry", "goa", "vizag", "visakhapatnam", "vijayawada", "mysore",
    "mysuru", "mangalore", "mangaluru", "surat", "nagpur", "lucknow", "kanpur", "bhopal", "patna",
    "vadodara", "ghaziabad", "ludhiana", "agra", "nashik", "faridabad", "meerut", "rajkot", "varanasi",
    "srinagar", "aurangabad", "dhanbad", "amritsar", "navi mumbai", "allahabad", "prayagraj", "howrah",
    "jabalpur", "gwalior", "jodhpur", "raipur", "kota", "guwahati", "solapur", "hubli", "dharwad",
    "bareilly", "moradabad", "tiruppur", "tirupur", "thiruvarur", "thanjavur", "dindigul", "tamil nadu",
    "tamilnadu", "karnataka", "telangana", "andhra pradesh", "maharashtra", "kerala", "gujarat",
    "rajasthan", "punjab", "haryana", "uttar pradesh", "west bengal", "odisha", "bihar", "madhya pradesh",
    "india", "usa", "us", "united states", "america", "uk", "united kingdom", "london", "britain",
    "canada", "toronto", "vancouver", "australia", "sydney", "melbourne", "germany", "berlin",
    "munich", "france", "paris", "netherlands", "amsterdam", "singapore", "dubai", "uae",
    "united arab emirates", "abu dhabi", "saudi arabia", "qatar", "doha", "kuwait", "bahrain",
    "oman", "ireland", "dublin", "sweden", "stockholm", "switzerland", "zurich", "new zealand",
    "europe", "asia", "middle east", "worldwide", "global", "remote", "hybrid", "on-site", "onsite",
    "wfh", "work from home", "work from office", "wfo", "in-office", "offshore", "onshore",
    "location", "locations", "city", "cities", "state", "states", "country", "countries", "address",
    "pincode", "zip code", "relocation", "relocate",

    # HR, hiring, and recruitment boilerplate
    "experience", "exp", "years", "yrs", "year", "yr", "months", "month", "days", "day", "duration",
    "4 months", "15 days", "notice period", "immediate", "immediate joiner", "immediate joiners", "joiner",
    "joiners", "joining", "salary", "ctc", "lpa", "per annum", "stipend", "compensation", "benefits",
    "perks", "shift", "shifts", "day shift", "night shift", "full time", "full-time", "part time",
    "part-time", "contract", "contractual", "permanent", "temporary", "freelance", "internship",
    "intern", "trainee", "fresher", "freshers", "junior", "mid-level", "senior", "lead", "principal",
    "executive", "candidate", "candidates", "applicant", "applicants", "job", "jobs", "role", "roles",
    "position", "positions", "vacancy", "vacancies", "opening", "openings", "hiring", "hire", "recruiter",
    "recruitment", "company", "client", "organization", "firm", "department", "team", "responsibilities",
    "responsibility", "requirements", "requirement", "description", "overview", "summary", "qualifications",
    "qualification", "criteria", "eligibility", "benchmark", "minimum", "maximum", "min", "max",
    "must have", "good to have", "nice to have", "required", "preferred", "mandatory", "optional",
    "bachelor", "bachelors", "master", "masters", "degree", "graduate", "graduation", "post graduate",
    "b.tech", "m.tech", "btech", "mtech", "b.e", "m.e", "be", "me", "bca", "mca", "bsc", "msc", "mba",
    "diploma", "school", "college", "university", "male", "female", "gender", "age", "resume", "cv",
    "profile", "contact", "phone", "mobile", "email", "mail", "interview", "assessment",

    # General English non-skill stop words
    "and", "the", "with", "for", "from", "using", "into", "over", "under", "between", "through",
    "during", "before", "after", "above", "below", "about", "against", "within", "without",
    "project", "developed", "working", "knowledge", "proficient", "good", "strong", "excellent",
    "system", "responsible", "created", "built", "managed", "implemented", "written", "workflow",
    "ability", "able", "proven", "track record", "hands-on", "daily", "routine", "tasks", "duties"
}

STOP_WORDS = EXCLUDED_NON_SKILLS


def is_valid_skill(name):
    """
    Strict validation to ensure only legitimate technical and domain skills
    are recognized or learned. Filters out locations, recruitment boilerplate,
    time durations, and stop words.
    """
    if not name:
        return False
    clean = name.strip().lower()
    if len(clean) < 2 or len(clean) > 35:
        return False
    if clean in EXCLUDED_NON_SKILLS:
        return False
    # Filter numeric / duration patterns like '3 years', '4 months', '15 days'
    if re.search(r'^\d+\s*(?:years?|yrs?|months?|days?|lpa|ctc)?$', clean):
        return False
    if re.search(r'^(?:location|experience|notice\s*period|immediate|salary|ctc)\b', clean):
        return False
    # Reject strings containing major location words
    for loc in ["chennai", "bangalore", "bengaluru", "hyderabad", "pune", "mumbai", "delhi", "noida", "gurgaon", "coimbatore", "remote", "hybrid", "onsite"]:
        if loc in clean.split():
            return False
    return True


# Domain boundary definitions to ensure software skills are NEVER classified as out-of-scope for tech roles
NON_IT_CROSS_DOMAIN_KEYWORDS = {
    "accounting", "tally", "tally prime", "gst", "taxation", "auditing", "financial reporting",
    "balance sheet", "general ledger", "payroll", "bookkeeping", "corporate finance",
    "dcf valuation", "equity research", "mergers and acquisitions", "wealth management",
    "talent acquisition", "technical recruitment", "headhunting", "sourcing", "employee engagement",
    "hr operations", "onboarding", "ats", "sales pipeline", "cold calling", "telecalling",
    "lead generation", "crm pipeline", "b2b sales", "client acquisition", "field sales",
    "supply chain", "logistics", "procurement", "inventory management", "fleet management"
}

IT_CROSS_DOMAIN_KEYWORDS = {
    "python", "javascript", "typescript", "c++", "c#", "java", "php", "ruby", "rust", "go", "golang",
    "html", "html5", "css", "css3", "tailwind css", "react", "react.js", "angular", "vue.js", "next.js",
    "node.js", "node", "express", "express.js", "django", "flask", "fastapi", "spring boot",
    "docker", "kubernetes", "aws", "azure", "gcp", "terraform", "ci/cd", "jenkins", "linux", "bash",
    "sql", "mysql", "postgresql", "mongodb", "redis", "cassandra", "git", "github", "gitlab",
    "machine learning", "deep learning", "pytorch", "tensorflow", "scikit-learn", "selenium", "postman"
}


def seed_skills_if_empty():
    """
    Ensure the Skill table is populated with initial skill data and cleaned of invalid tokens.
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
            if is_valid_skill(item["name"])
        ]
        Skill.objects.bulk_create(skill_objects, ignore_conflicts=True)

    # Prune any historically learned locations, boilerplate, or invalid tokens
    for s in Skill.objects.all():
        if not is_valid_skill(s.name):
            s.delete()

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
    Strictly filters out locations, cities, recruitment boilerplate, and stop words.
    """
    pattern = r'(?:skills|technologies|tech stack|tools|frameworks|libraries|competencies|proficient with|knowledge of|requirements)[:\s\-]+([^\n\r\.\;]{10,250})'
    matches = re.findall(pattern, raw_text, re.IGNORECASE)

    extracted_tokens = []
    for match in matches:
        tokens = re.split(r'[,\|\•\/\;\(\)]', match)
        for token in tokens:
            cleaned = token.strip().lower()
            cleaned = re.sub(r'[^a-zA-Z0-9\+\#\.\- ]', '', cleaned).strip()
            if is_valid_skill(cleaned):
                extracted_tokens.append(cleaned)

    newly_learned = []
    for token in set(extracted_tokens):
        if not is_valid_skill(token):
            continue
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


def build_custom_role_definition(role_name, normalized_domain):
    """
    Dynamically constructs a tailored evaluation benchmark for a user-specified
    custom or 'Others' job role title (e.g., 'DevOps Engineer', 'Flutter Developer',
    'Graphic Designer', 'HR Recruiter', 'Data Analyst').
    """
    clean_target = str(role_name).strip()
    role_lower = clean_target.lower()

    # Pre-mapped domain competencies for common specialized roles
    role_keyword_map = {
        "software": ["python", "javascript", "java", "sql", "git", "rest api", "html5", "css3", "react", "node.js", "docker", "typescript", "tailwind css", "mongodb", "postgresql", "data structures", "algorithms"],
        "developer": ["javascript", "python", "react", "node.js", "sql", "git", "rest api", "html5", "css3", "docker", "typescript", "tailwind css", "postgresql"],
        "engineer": ["python", "java", "c++", "sql", "git", "data structures", "algorithms", "system design", "docker", "linux", "rest api"],
        "web": ["html5", "css3", "javascript", "react", "tailwind css", "node.js", "typescript", "git", "rest api", "responsive design"],
        "full stack": ["javascript", "react", "node.js", "html5", "css3", "sql", "mongodb", "postgresql", "rest api", "git", "docker", "tailwind css"],
        "backend": ["node.js", "python", "java", "sql", "postgresql", "mongodb", "rest api", "docker", "express.js", "django", "fastapi", "git"],
        "devops": ["docker", "kubernetes", "ci/cd", "jenkins", "aws", "terraform", "linux", "git", "ansible", "bash", "monitoring"],
        "cloud": ["aws", "azure", "google cloud platform", "docker", "kubernetes", "terraform", "microservices", "linux"],
        "flutter": ["flutter", "dart", "mobile development", "android", "ios", "rest api", "firebase", "state management", "git"],
        "android": ["android", "kotlin", "java", "mobile development", "rest api", "sqlite", "git", "xml"],
        "ios": ["ios", "swift", "objective-c", "mobile development", "rest api", "xcode", "git", "cocoapods"],
        "frontend": ["react", "javascript", "typescript", "html5", "css3", "next.js", "tailwind css", "redux", "git", "rest api"],
        "ui": ["figma", "ui/ux design", "wireframing", "prototyping", "adobe xd", "user research", "responsive design", "css3"],
        "ux": ["figma", "ui/ux design", "wireframing", "prototyping", "user research", "usability testing", "adobe xd"],
        "design": ["figma", "ui/ux design", "wireframing", "prototyping", "adobe photoshop", "adobe illustrator", "graphic design"],
        "python": ["python", "django", "flask", "fastapi", "sql", "postgresql", "rest api", "docker", "git"],
        "node": ["node.js", "express.js", "javascript", "typescript", "mongodb", "postgresql", "rest api", "docker", "git"],
        "react": ["react", "javascript", "typescript", "redux", "html5", "css3", "tailwind css", "next.js", "git", "rest api"],
        "java": ["java", "spring boot", "microservices", "sql", "postgresql", "hibernate", "rest api", "docker", "git"],
        "qa": ["manual testing", "automation testing", "selenium", "cypress", "unit testing", "test cases", "jira", "api testing"],
        "test": ["manual testing", "automation testing", "selenium", "test cases", "unit testing", "jira", "postman"],
        "data analyst": ["sql", "python", "power bi", "tableau", "excel", "data analysis", "data visualization", "pandas"],
        "data scien": ["python", "machine learning", "deep learning", "sql", "pandas", "numpy", "scikit-learn", "data analysis"],
        "marketing": ["digital marketing", "seo", "sem", "social media marketing", "google analytics", "content marketing", "lead generation"],
        "hr": ["talent acquisition", "screening", "sourcing", "employee engagement", "hr operations", "onboarding", "payroll", "interviewing"],
        "recruit": ["talent acquisition", "technical recruitment", "sourcing", "screening", "headhunting", "onboarding", "ats"],
        "sales": ["sales pipeline", "lead generation", "crm", "b2b sales", "client acquisition", "negotiation", "relationship management"],
        "account": ["accounting", "financial reporting", "tally", "taxation", "gst", "auditing", "excel", "budgeting"],
        "finance": ["financial analysis", "accounting", "financial modeling", "budgeting", "excel", "forecasting", "variance analysis"]
    }

    matched_kw_skills = []
    for kw, skills in role_keyword_map.items():
        if kw in role_lower:
            matched_kw_skills.extend(skills)

    domain_skills_qs = Skill.objects.filter(domain=normalized_domain)
    db_skills = [s.name.lower() for s in domain_skills_qs if is_valid_skill(s.name)]

    role_words = [w for w in re.findall(r'[a-zA-Z]+', role_lower) if len(w) > 2 and w not in ["developer", "engineer", "specialist", "manager", "lead", "analyst", "officer"]]
    additional_matched = []
    for s in db_skills:
        if any(w in s for w in role_words):
            additional_matched.append(s)

    combined_pool = []
    for s in matched_kw_skills + additional_matched:
        if s not in combined_pool and is_valid_skill(s):
            combined_pool.append(s)

    # Fallback to domain foundational skills if pool is small
    if len(combined_pool) < 8:
        if normalized_domain == "IT":
            it_foundations = ["python", "javascript", "react", "node.js", "sql", "git", "rest api", "html5", "css3", "docker", "tailwind css", "postgresql", "data structures"]
            for s in it_foundations:
                if s not in combined_pool and is_valid_skill(s):
                    combined_pool.append(s)
        for s in db_skills[:14]:
            if s not in combined_pool:
                combined_pool.append(s)

    primary = combined_pool[:7]
    secondary = combined_pool[7:14]

    slug = re.sub(r'[^a-z0-9]+', '-', role_lower).strip('-') or 'custom-role'

    return {
        "id": f"custom-{slug}",
        "name": clean_target.title(),
        "icon": "🎯",
        "desc": f"Custom screening criteria tailored for {clean_target.title()}",
        "primary_skills": primary,
        "secondary_skills": secondary,
        "is_custom": True
    }


def get_role_definition(job_type, role_identifier=""):
    """
    Finds the matching role definition from JOB_ROLES by ID or name.
    Falls back to building a custom role definition if role_identifier is custom.
    """
    normalized_domain = "IT" if str(job_type).strip().upper() in ["IT", "SOFTWARE", "TECH"] else "NON_IT"
    roles_list = JOB_ROLES.get(normalized_domain, JOB_ROLES["IT"])

    if role_identifier:
        clean_target = str(role_identifier).strip().lower()
        for r in roles_list:
            if r["id"].lower() == clean_target or r["name"].lower() == clean_target:
                return r

        # Custom / Other Role entered by user!
        return build_custom_role_definition(role_identifier, normalized_domain)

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

        # Bonus reward for additional technical competencies
        additional_skills_count = sum(1 for s in matched_skills if s not in role_all_desired)
        bonus_tech_pts = min(additional_skills_count * 2.0, 10.0)

        role_benchmark_score = round(min(primary_pts + sec_pts + fund_pts + bonus_tech_pts, 100.0), 1)
    else:
        primary_ratio = len(role_primary_matched) / max(len(role_primary) * 0.6, 1)
        primary_pts = min(primary_ratio * 70.0, 70.0)

        sec_ratio = len(role_secondary_matched) / max(len(role_secondary) * 0.5, 1)
        sec_pts = min(sec_ratio * 30.0, 30.0)

        additional_skills_count = sum(1 for s in matched_skills if s not in role_all_desired)
        bonus_pts = min(additional_skills_count * 2.0, 10.0)

        role_benchmark_score = round(min(primary_pts + sec_pts + bonus_pts, 100.0), 1)

    if has_jd and jd_score is not None:
        final_score = round((0.60 * jd_score) + (0.40 * role_benchmark_score), 1)
    else:
        final_score = role_benchmark_score

    final_score = max(0.0, min(100.0, final_score))

    # Relevant matched skills for this specific role:
    # Prioritizes primary/secondary role skills, followed by complementary domain skills
    desired_matched = [s for s in matched_skills if s in role_all_desired]
    additional_matched = [s for s in matched_skills if s not in role_all_desired]
    role_matched = desired_matched + additional_matched
    if len(role_matched) == 0:
        role_matched = matched_skills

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
    # ONLY skills from an unrelated cross-domain (e.g., Non-IT business skills in a tech role)
    # Valid software, web, database, or engineering skills are NEVER marked as irrelevant!
    all_found = all_resume_skills or matched_skills
    irrelevant = []
    for s in all_found:
        if normalized_domain == "IT":
            if s in NON_IT_CROSS_DOMAIN_KEYWORDS and s not in IT_CROSS_DOMAIN_KEYWORDS:
                if s not in irrelevant:
                    irrelevant.append(s)
        else:
            if s in IT_CROSS_DOMAIN_KEYWORDS and s not in NON_IT_CROSS_DOMAIN_KEYWORDS:
                if s not in irrelevant:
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
            s_name = skill_obj.name.lower().strip()
            if not is_valid_skill(s_name):
                continue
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
            # Irrelevant: strictly cross-domain skills (e.g. Non-IT accounting/taxation skills in IT resume)
            if normalized_domain == "IT":
                irrelevant_skills_final = [s for s in other_domain_skills if is_valid_skill(s) and s not in IT_CROSS_DOMAIN_KEYWORDS][:10]
            else:
                irrelevant_skills_final = [s for s in other_domain_skills if is_valid_skill(s) and s not in NON_IT_CROSS_DOMAIN_KEYWORDS][:10]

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
        # Standard Role Benchmark (IT or Non-IT) or Custom Role
        role = get_role_definition(normalized_domain, role_name)
        resolved_role_name = role["name"]

        # Call external AI platform (Google Gemini 2.5 Flash / OpenAI) if API key configured
        ai_platform_eval = evaluate_with_ai_platform(
            raw_text=raw_text,
            role_name=resolved_role_name,
            domain=normalized_domain,
            job_description=job_description if has_jd else "",
            candidate_name=candidate_name
        )

        all_roles_evaluations = {}
        domain_roles = list(JOB_ROLES.get(normalized_domain, JOB_ROLES["IT"]))
        if role.get("is_custom"):
            domain_roles.insert(0, role)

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

        if ai_platform_eval:
            final_score = ai_platform_eval["score"]
            eligibility_status = ai_platform_eval["eligibility_status"]
            insights = ai_platform_eval["ai_insights"]
            matched_skills_final = ai_platform_eval["matched_skills"] or active_eval["matched_skills"]
            missing_skills_final = ai_platform_eval["missing_skills"] or active_eval["missing_skills"]
            raw_ai_irrelevant = ai_platform_eval.get("irrelevant_skills", [])
            if normalized_domain == "IT":
                irrelevant_skills_final = [s for s in raw_ai_irrelevant if s not in IT_CROSS_DOMAIN_KEYWORDS and is_valid_skill(s)][:10]
            else:
                irrelevant_skills_final = [s for s in raw_ai_irrelevant if s not in NON_IT_CROSS_DOMAIN_KEYWORDS and is_valid_skill(s)][:10]
        else:
            final_score = active_eval["score"]
            eligibility_status = active_eval["eligibility_status"]
            insights = active_eval["ai_insights"]
            matched_skills_final = active_eval["matched_skills"]
            missing_skills_final = active_eval["missing_skills"]
            # Strictly cross-domain skills: e.g. Non-IT skills in IT resume
            # Software/dev/web/database skills are NEVER irrelevant for an IT role!
            if normalized_domain == "IT":
                cross_domain_found = [s for s in other_domain_skills if is_valid_skill(s) and s not in IT_CROSS_DOMAIN_KEYWORDS]
                for s in active_eval.get("irrelevant_skills", []):
                    if s not in cross_domain_found and s not in IT_CROSS_DOMAIN_KEYWORDS and is_valid_skill(s):
                        cross_domain_found.append(s)
                irrelevant_skills_final = cross_domain_found[:10]
            else:
                cross_domain_found = [s for s in other_domain_skills if is_valid_skill(s) and s not in NON_IT_CROSS_DOMAIN_KEYWORDS]
                for s in active_eval.get("irrelevant_skills", []):
                    if s not in cross_domain_found and s not in NON_IT_CROSS_DOMAIN_KEYWORDS and is_valid_skill(s):
                        cross_domain_found.append(s)
                irrelevant_skills_final = cross_domain_found[:10]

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
