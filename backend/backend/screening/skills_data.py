"""
Seed catalog of comprehensive IT and Non-IT skills organized by domain and category.
Used to bootstrap the database and power the AI learning & screening engine.
"""

JOB_ROLES = {
    "IT": [
        {
            "id": "full-stack",
            "name": "Full Stack Developer",
            "primary_skills": ["javascript", "react", "node.js", "python", "django", "sql", "postgresql", "rest api", "html", "css", "git"],
            "secondary_skills": ["docker", "typescript", "mongodb", "aws", "tailwind css", "unit testing", "ci/cd", "microservices"],
            "description": "Designs and builds end-to-end web applications covering responsive frontend UI, scalable backend services, and databases."
        },
        {
            "id": "backend",
            "name": "Backend Developer",
            "primary_skills": ["python", "java", "node.js", "django", "fastapi", "spring boot", "sql", "postgresql", "rest api", "docker"],
            "secondary_skills": ["redis", "microservices", "mongodb", "aws", "linux", "system design", "kafka", "ci/cd", "unit testing"],
            "description": "Architects high-performance server-side APIs, database schemas, and microservice infrastructure."
        },
        {
            "id": "frontend",
            "name": "Frontend Developer",
            "primary_skills": ["javascript", "typescript", "react", "html", "css", "tailwind css", "redux", "next.js", "git"],
            "secondary_skills": ["vue.js", "angular", "bootstrap", "rest api", "unit testing", "figma"],
            "description": "Crafts responsive, accessible, interactive web interfaces and seamless client-side user experiences."
        },
        {
            "id": "data-science",
            "name": "Data Scientist / ML Engineer",
            "primary_skills": ["python", "machine learning", "deep learning", "pandas", "numpy", "scikit-learn", "sql", "pytorch", "tensorflow"],
            "secondary_skills": ["nlp", "computer vision", "artificial intelligence", "data analysis", "docker", "aws", "tableau", "power bi"],
            "description": "Develops predictive models, neural networks, machine learning algorithms, and deep data analysis pipelines."
        },
        {
            "id": "devops",
            "name": "DevOps / Cloud Engineer",
            "primary_skills": ["docker", "kubernetes", "aws", "linux", "ci/cd", "terraform", "git", "bash", "jenkins"],
            "secondary_skills": ["azure", "gcp", "ansible", "shell scripting", "python", "github actions", "microservices"],
            "description": "Automates CI/CD pipelines, container orchestration, cloud infrastructure, and site reliability."
        },
        {
            "id": "data-analyst",
            "name": "Data Analyst",
            "primary_skills": ["sql", "excel", "advanced excel", "data analysis", "power bi", "tableau", "python", "pandas"],
            "secondary_skills": ["statistics", "r", "mysql", "postgresql", "communication", "problem solving"],
            "description": "Extracts insights from business datasets, builds dashboards, and drives data-informed decisions."
        },
        {
            "id": "qa-tester",
            "name": "QA / Automation Tester",
            "primary_skills": ["selenium", "unit testing", "automation testing", "python", "java", "jira", "git", "rest api"],
            "secondary_skills": ["cypress", "postman", "agile", "scrum", "ci/cd", "sql"],
            "description": "Verifies software quality through automated test scripts, regression testing, and bug tracking."
        },
        {
            "id": "cybersecurity",
            "name": "Cybersecurity Analyst",
            "primary_skills": ["network security", "cybersecurity", "linux", "penetration testing", "firewalls", "python", "bash"],
            "secondary_skills": ["vulnerability assessment", "incident response", "siem", "cryptography", "cloud security", "aws"],
            "description": "Protects networks, applications, and cloud environments against vulnerabilities and security breaches."
        },
        {
            "id": "mobile-dev",
            "name": "Mobile App Developer",
            "primary_skills": ["flutter", "react native", "swift", "kotlin", "dart", "mobile development", "git", "rest api"],
            "secondary_skills": ["android", "ios", "firebase", "typescript", "unit testing", "sqlite"],
            "description": "Builds performant cross-platform or native mobile applications for iOS and Android devices."
        },
        {
            "id": "software-engineer",
            "name": "Software Engineer (General)",
            "primary_skills": ["python", "java", "javascript", "c++", "data structures", "algorithms", "oop", "sql", "git"],
            "secondary_skills": ["system design", "rest api", "docker", "agile", "unit testing", "linux"],
            "description": "Applies fundamental computer science, data structures, and algorithms to build scalable software systems."
        }
    ],
    "NON_IT": [
        {
            "id": "accountant",
            "name": "Accountant / Financial Analyst",
            "primary_skills": ["accounting", "financial modeling", "tally", "excel", "advanced excel", "auditing", "finance"],
            "secondary_skills": ["taxation", "budgeting", "financial reporting", "payroll", "communication"],
            "description": "Manages financial records, budgets, general ledgers, tax filings, and strategic financial planning."
        },
        {
            "id": "digital-marketing",
            "name": "Digital Marketing Specialist",
            "primary_skills": ["digital marketing", "seo", "social media marketing", "google analytics", "content marketing", "lead generation"],
            "secondary_skills": ["sem", "email marketing", "crm", "copywriting", "communication"],
            "description": "Executes inbound growth strategies, SEO optimization, social campaigns, and performance marketing."
        },
        {
            "id": "hr-executive",
            "name": "Human Resources (HR) Executive",
            "primary_skills": ["human resources", "recruitment", "talent acquisition", "payroll", "employee relations", "communication"],
            "secondary_skills": ["hris", "onboarding", "performance management", "leadership", "problem solving"],
            "description": "Coordinates full-cycle recruitment, talent management, employee engagement, and HR compliance."
        },
        {
            "id": "sales-bd",
            "name": "Sales & Business Development",
            "primary_skills": ["sales", "lead generation", "crm", "business development", "negotiation", "communication"],
            "secondary_skills": ["client relationship", "market research", "presentation", "cold calling", "leadership"],
            "description": "Drives revenue acquisition, builds client relationships, manages sales pipelines, and closes deals."
        },
        {
            "id": "operations",
            "name": "Operations / Supply Chain Manager",
            "primary_skills": ["operations", "supply chain", "project management", "inventory management", "process improvement", "excel"],
            "secondary_skills": ["logistics", "vendor management", "problem solving", "leadership", "budgeting"],
            "description": "Optimizes supply chain workflows, operational bottlenecks, vendor partnerships, and logistics delivery."
        },
        {
            "id": "customer-support",
            "name": "Customer Support Specialist",
            "primary_skills": ["customer support", "client communication", "problem solving", "crm", "active listening", "troubleshooting"],
            "secondary_skills": ["zendesk", "conflict resolution", "email communication", "ms office"],
            "description": "Delivers empathetic and fast query resolution, client retention, and technical customer service."
        },
        {
            "id": "business-analyst",
            "name": "Business Analyst (Non-IT)",
            "primary_skills": ["business analysis", "excel", "advanced excel", "data analysis", "process modeling", "stakeholder management"],
            "secondary_skills": ["powerpoint", "project management", "requirements gathering", "communication", "problem solving"],
            "description": "Analyzes business requirements, organizational workflows, and bridges business needs with operational execution."
        }
    ]
}

INITIAL_SKILLS = [
    # ------------------ IT: PROGRAMMING LANGUAGES ------------------
    {"name": "python", "category": "Programming Languages", "domain": "IT", "weight": 1.2},
    {"name": "java", "category": "Programming Languages", "domain": "IT", "weight": 1.2},
    {"name": "javascript", "category": "Programming Languages", "domain": "IT", "weight": 1.2},
    {"name": "typescript", "category": "Programming Languages", "domain": "IT", "weight": 1.1},
    {"name": "c++", "category": "Programming Languages", "domain": "IT", "weight": 1.1},
    {"name": "c#", "category": "Programming Languages", "domain": "IT", "weight": 1.1},
    {"name": "c", "category": "Programming Languages", "domain": "IT", "weight": 0.9},
    {"name": "go", "category": "Programming Languages", "domain": "IT", "weight": 1.1},
    {"name": "golang", "category": "Programming Languages", "domain": "IT", "weight": 1.1},
    {"name": "rust", "category": "Programming Languages", "domain": "IT", "weight": 1.1},
    {"name": "php", "category": "Programming Languages", "domain": "IT", "weight": 1.0},
    {"name": "ruby", "category": "Programming Languages", "domain": "IT", "weight": 1.0},
    {"name": "swift", "category": "Programming Languages", "domain": "IT", "weight": 1.0},
    {"name": "kotlin", "category": "Programming Languages", "domain": "IT", "weight": 1.0},
    {"name": "dart", "category": "Programming Languages", "domain": "IT", "weight": 0.9},
    {"name": "scala", "category": "Programming Languages", "domain": "IT", "weight": 0.9},
    {"name": "r", "category": "Programming Languages", "domain": "IT", "weight": 0.9},
    {"name": "bash", "category": "Programming Languages", "domain": "IT", "weight": 0.8},
    {"name": "shell scripting", "category": "Programming Languages", "domain": "IT", "weight": 0.8},

    # ------------------ IT: FRAMEWORKS & LIBRARIES ------------------
    {"name": "django", "category": "Web & Backend Frameworks", "domain": "IT", "weight": 1.2},
    {"name": "fastapi", "category": "Web & Backend Frameworks", "domain": "IT", "weight": 1.1},
    {"name": "flask", "category": "Web & Backend Frameworks", "domain": "IT", "weight": 1.0},
    {"name": "react", "category": "Frontend Frameworks", "domain": "IT", "weight": 1.2},
    {"name": "react.js", "category": "Frontend Frameworks", "domain": "IT", "weight": 1.2},
    {"name": "angular", "category": "Frontend Frameworks", "domain": "IT", "weight": 1.1},
    {"name": "vue.js", "category": "Frontend Frameworks", "domain": "IT", "weight": 1.0},
    {"name": "next.js", "category": "Frontend Frameworks", "domain": "IT", "weight": 1.1},
    {"name": "node.js", "category": "Web & Backend Frameworks", "domain": "IT", "weight": 1.2},
    {"name": "express.js", "category": "Web & Backend Frameworks", "domain": "IT", "weight": 1.0},
    {"name": "spring boot", "category": "Web & Backend Frameworks", "domain": "IT", "weight": 1.2},
    {"name": "spring", "category": "Web & Backend Frameworks", "domain": "IT", "weight": 1.0},
    {"name": "asp.net", "category": "Web & Backend Frameworks", "domain": "IT", "weight": 1.1},
    {"name": ".net", "category": "Web & Backend Frameworks", "domain": "IT", "weight": 1.1},
    {"name": "laravel", "category": "Web & Backend Frameworks", "domain": "IT", "weight": 1.0},
    {"name": "flutter", "category": "Mobile App Frameworks", "domain": "IT", "weight": 1.0},
    {"name": "react native", "category": "Mobile App Frameworks", "domain": "IT", "weight": 1.0},
    {"name": "html", "category": "Web Standards & UI", "domain": "IT", "weight": 0.8},
    {"name": "html5", "category": "Web Standards & UI", "domain": "IT", "weight": 0.8},
    {"name": "css", "category": "Web Standards & UI", "domain": "IT", "weight": 0.8},
    {"name": "css3", "category": "Web Standards & UI", "domain": "IT", "weight": 0.8},
    {"name": "tailwind css", "category": "Web Standards & UI", "domain": "IT", "weight": 0.9},
    {"name": "bootstrap", "category": "Web Standards & UI", "domain": "IT", "weight": 0.8},
    {"name": "redux", "category": "Frontend Frameworks", "domain": "IT", "weight": 0.9},

    # ------------------ IT: DATABASES & STORAGE ------------------
    {"name": "sql", "category": "Databases & Storage", "domain": "IT", "weight": 1.1},
    {"name": "mysql", "category": "Databases & Storage", "domain": "IT", "weight": 1.1},
    {"name": "postgresql", "category": "Databases & Storage", "domain": "IT", "weight": 1.2},
    {"name": "mongodb", "category": "Databases & Storage", "domain": "IT", "weight": 1.1},
    {"name": "redis", "category": "Databases & Storage", "domain": "IT", "weight": 1.0},
    {"name": "sqlite", "category": "Databases & Storage", "domain": "IT", "weight": 0.9},
    {"name": "oracle", "category": "Databases & Storage", "domain": "IT", "weight": 1.0},
    {"name": "cassandra", "category": "Databases & Storage", "domain": "IT", "weight": 0.9},
    {"name": "dynamodb", "category": "Databases & Storage", "domain": "IT", "weight": 0.9},
    {"name": "elasticsearch", "category": "Databases & Storage", "domain": "IT", "weight": 0.9},

    # ------------------ IT: CLOUD, DEVOPS & INFRASTRUCTURE ------------------
    {"name": "aws", "category": "Cloud & DevOps", "domain": "IT", "weight": 1.2},
    {"name": "amazon web services", "category": "Cloud & DevOps", "domain": "IT", "weight": 1.2},
    {"name": "azure", "category": "Cloud & DevOps", "domain": "IT", "weight": 1.1},
    {"name": "gcp", "category": "Cloud & DevOps", "domain": "IT", "weight": 1.0},
    {"name": "google cloud", "category": "Cloud & DevOps", "domain": "IT", "weight": 1.0},
    {"name": "docker", "category": "Cloud & DevOps", "domain": "IT", "weight": 1.2},
    {"name": "kubernetes", "category": "Cloud & DevOps", "domain": "IT", "weight": 1.1},
    {"name": "ci/cd", "category": "Cloud & DevOps", "domain": "IT", "weight": 1.0},
    {"name": "jenkins", "category": "Cloud & DevOps", "domain": "IT", "weight": 0.9},
    {"name": "github actions", "category": "Cloud & DevOps", "domain": "IT", "weight": 0.9},
    {"name": "git", "category": "Cloud & DevOps", "domain": "IT", "weight": 1.0},
    {"name": "github", "category": "Cloud & DevOps", "domain": "IT", "weight": 0.9},
    {"name": "gitlab", "category": "Cloud & DevOps", "domain": "IT", "weight": 0.9},
    {"name": "linux", "category": "Cloud & DevOps", "domain": "IT", "weight": 1.0},
    {"name": "terraform", "category": "Cloud & DevOps", "domain": "IT", "weight": 0.9},
    {"name": "ansible", "category": "Cloud & DevOps", "domain": "IT", "weight": 0.8},

    # ------------------ IT: AI, MACHINE LEARNING & DATA ------------------
    {"name": "machine learning", "category": "AI & Data Science", "domain": "IT", "weight": 1.2},
    {"name": "deep learning", "category": "AI & Data Science", "domain": "IT", "weight": 1.1},
    {"name": "artificial intelligence", "category": "AI & Data Science", "domain": "IT", "weight": 1.1},
    {"name": "pytorch", "category": "AI & Data Science", "domain": "IT", "weight": 1.1},
    {"name": "tensorflow", "category": "AI & Data Science", "domain": "IT", "weight": 1.1},
    {"name": "pandas", "category": "AI & Data Science", "domain": "IT", "weight": 1.0},
    {"name": "numpy", "category": "AI & Data Science", "domain": "IT", "weight": 1.0},
    {"name": "scikit-learn", "category": "AI & Data Science", "domain": "IT", "weight": 1.0},
    {"name": "data analysis", "category": "AI & Data Science", "domain": "IT", "weight": 1.0},
    {"name": "nlp", "category": "AI & Data Science", "domain": "IT", "weight": 1.0},
    {"name": "computer vision", "category": "AI & Data Science", "domain": "IT", "weight": 1.0},
    {"name": "power bi", "category": "AI & Data Science", "domain": "IT", "weight": 0.9},
    {"name": "tableau", "category": "AI & Data Science", "domain": "IT", "weight": 0.9},

    # ------------------ IT: QA, SECURITY & ARCHITECTURE ------------------
    {"name": "selenium", "category": "QA & Testing", "domain": "IT", "weight": 1.1},
    {"name": "cypress", "category": "QA & Testing", "domain": "IT", "weight": 1.0},
    {"name": "automation testing", "category": "QA & Testing", "domain": "IT", "weight": 1.1},
    {"name": "postman", "category": "QA & Testing", "domain": "IT", "weight": 1.0},
    {"name": "network security", "category": "Cybersecurity", "domain": "IT", "weight": 1.2},
    {"name": "cybersecurity", "category": "Cybersecurity", "domain": "IT", "weight": 1.2},
    {"name": "penetration testing", "category": "Cybersecurity", "domain": "IT", "weight": 1.1},
    {"name": "firewalls", "category": "Cybersecurity", "domain": "IT", "weight": 1.0},
    {"name": "rest api", "category": "Core CS & Architecture", "domain": "IT", "weight": 1.1},
    {"name": "graphql", "category": "Core CS & Architecture", "domain": "IT", "weight": 0.9},
    {"name": "microservices", "category": "Core CS & Architecture", "domain": "IT", "weight": 1.1},
    {"name": "data structures", "category": "Core CS & Architecture", "domain": "IT", "weight": 1.1},
    {"name": "algorithms", "category": "Core CS & Architecture", "domain": "IT", "weight": 1.1},
    {"name": "system design", "category": "Core CS & Architecture", "domain": "IT", "weight": 1.1},
    {"name": "oop", "category": "Core CS & Architecture", "domain": "IT", "weight": 1.0},
    {"name": "object-oriented programming", "category": "Core CS & Architecture", "domain": "IT", "weight": 1.0},
    {"name": "agile", "category": "Core CS & Architecture", "domain": "IT", "weight": 0.9},
    {"name": "scrum", "category": "Core CS & Architecture", "domain": "IT", "weight": 0.9},
    {"name": "jira", "category": "Core CS & Architecture", "domain": "IT", "weight": 0.8},
    {"name": "unit testing", "category": "Core CS & Architecture", "domain": "IT", "weight": 0.9},
    {"name": "kafka", "category": "Core CS & Architecture", "domain": "IT", "weight": 0.9},
    {"name": "websockets", "category": "Core CS & Architecture", "domain": "IT", "weight": 0.9},

    # ------------------ NON-IT SKILLS ------------------
    {"name": "accounting", "category": "Finance & Accounting", "domain": "NON_IT", "weight": 1.2},
    {"name": "financial modeling", "category": "Finance & Accounting", "domain": "NON_IT", "weight": 1.2},
    {"name": "tally", "category": "Finance & Accounting", "domain": "NON_IT", "weight": 1.1},
    {"name": "auditing", "category": "Finance & Accounting", "domain": "NON_IT", "weight": 1.1},
    {"name": "finance", "category": "Finance & Accounting", "domain": "NON_IT", "weight": 1.1},
    {"name": "taxation", "category": "Finance & Accounting", "domain": "NON_IT", "weight": 1.0},
    {"name": "excel", "category": "Office & Productivity", "domain": "NON_IT", "weight": 1.2},
    {"name": "advanced excel", "category": "Office & Productivity", "domain": "NON_IT", "weight": 1.2},
    {"name": "powerpoint", "category": "Office & Productivity", "domain": "NON_IT", "weight": 0.9},
    {"name": "ms office", "category": "Office & Productivity", "domain": "NON_IT", "weight": 0.9},
    {"name": "digital marketing", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.2},
    {"name": "seo", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.0},
    {"name": "social media marketing", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.0},
    {"name": "content marketing", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.0},
    {"name": "google analytics", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.0},
    {"name": "sales", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.1},
    {"name": "lead generation", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.0},
    {"name": "business development", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.1},
    {"name": "negotiation", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.0},
    {"name": "crm", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.0},
    {"name": "human resources", "category": "HR & Management", "domain": "NON_IT", "weight": 1.1},
    {"name": "recruitment", "category": "HR & Management", "domain": "NON_IT", "weight": 1.0},
    {"name": "talent acquisition", "category": "HR & Management", "domain": "NON_IT", "weight": 1.1},
    {"name": "payroll", "category": "HR & Management", "domain": "NON_IT", "weight": 1.0},
    {"name": "supply chain", "category": "Operations & Logistics", "domain": "NON_IT", "weight": 1.0},
    {"name": "operations", "category": "Operations & Logistics", "domain": "NON_IT", "weight": 1.0},
    {"name": "inventory management", "category": "Operations & Logistics", "domain": "NON_IT", "weight": 1.0},
    {"name": "communication", "category": "Core Professional Skills", "domain": "NON_IT", "weight": 1.1},
    {"name": "leadership", "category": "Core Professional Skills", "domain": "NON_IT", "weight": 1.0},
    {"name": "project management", "category": "Core Professional Skills", "domain": "NON_IT", "weight": 1.1},
    {"name": "problem solving", "category": "Core Professional Skills", "domain": "NON_IT", "weight": 1.0},
    {"name": "customer support", "category": "Core Professional Skills", "domain": "NON_IT", "weight": 1.0},
    {"name": "business analysis", "category": "Business Analysis", "domain": "NON_IT", "weight": 1.1},
]
