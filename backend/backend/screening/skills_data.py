"""
Comprehensive catalog of IT and Non-IT skills and expanded real-world job roles.
Used to bootstrap the database and power the AI learning & screening engine.
"""

JOB_ROLES = {
    "IT": [
        {
            "id": "software-developer",
            "name": "Software Developer",
            "icon": "💻",
            "primary_skills": ["python", "javascript", "java", "sql", "git", "rest api", "html5", "css3", "react", "node.js"],
            "secondary_skills": ["docker", "typescript", "tailwind css", "mongodb", "postgresql", "data structures", "algorithms", "unit testing", "ci/cd", "linux"],
            "desc": "Designs, develops, tests, and maintains robust modern software applications, services, and web solutions."
        },
        {
            "id": "full-stack",
            "name": "Full Stack Developer",
            "icon": "🌐",
            "primary_skills": ["javascript", "react", "node.js", "python", "django", "sql", "postgresql", "rest api", "html", "css", "git"],
            "secondary_skills": ["docker", "typescript", "mongodb", "aws", "tailwind css", "unit testing", "ci/cd", "microservices"],
            "desc": "Designs and builds responsive frontend UI, scalable server APIs, and database persistence."
        },
        {
            "id": "ai-engineer",
            "name": "AI / Machine Learning Engineer",
            "icon": "🤖",
            "primary_skills": ["python", "machine learning", "deep learning", "pytorch", "tensorflow", "scikit-learn", "numpy", "pandas", "sql"],
            "secondary_skills": ["nlp", "computer vision", "docker", "mlops", "aws", "fastapi", "data analysis", "git"],
            "desc": "Architects predictive models, neural network architectures, ML training pipelines, and data processing."
        },
        {
            "id": "genai-engineer",
            "name": "Generative AI & LLM Engineer",
            "icon": "✨",
            "primary_skills": ["python", "langchain", "rag", "llm", "transformers", "pytorch", "prompt engineering", "openai", "hugging face", "vector database"],
            "secondary_skills": ["fastapi", "docker", "pinecone", "chromadb", "nlp", "aws", "git", "fine-tuning"],
            "desc": "Develops Retrieval-Augmented Generation (RAG) agents, LLM integrations, and generative workflows."
        },
        {
            "id": "backend",
            "name": "Backend Developer",
            "icon": "⚙️",
            "primary_skills": ["python", "java", "node.js", "django", "fastapi", "spring boot", "sql", "postgresql", "rest api", "docker"],
            "secondary_skills": ["redis", "microservices", "mongodb", "aws", "linux", "system design", "kafka", "ci/cd", "unit testing"],
            "desc": "Architects high-performance server-side APIs, database schemas, and microservice infrastructure."
        },
        {
            "id": "frontend",
            "name": "Frontend Developer",
            "icon": "🎨",
            "primary_skills": ["javascript", "typescript", "react", "html", "css", "tailwind css", "redux", "next.js", "git"],
            "secondary_skills": ["vue.js", "angular", "bootstrap", "rest api", "unit testing", "figma", "websockets"],
            "desc": "Crafts accessible, high-performance web interfaces and seamless client-side user experiences."
        },
        {
            "id": "data-scientist",
            "name": "Data Scientist",
            "icon": "🧪",
            "primary_skills": ["python", "statistics", "machine learning", "pandas", "numpy", "scikit-learn", "sql", "data analysis", "r"],
            "secondary_skills": ["tableau", "power bi", "deep learning", "jupyter", "nlp", "feature engineering", "data visualization"],
            "desc": "Discovers predictive patterns, builds statistical algorithms, and translates raw data into business intelligence."
        },
        {
            "id": "devops",
            "name": "DevOps & Cloud Architect",
            "icon": "☁️",
            "primary_skills": ["docker", "kubernetes", "aws", "linux", "ci/cd", "terraform", "git", "bash", "jenkins"],
            "secondary_skills": ["azure", "gcp", "ansible", "shell scripting", "python", "github actions", "microservices", "prometheus"],
            "desc": "Automates continuous integration/continuous deployment, cloud infrastructure, and site reliability."
        },
        {
            "id": "data-analyst",
            "name": "Data Analyst",
            "icon": "📊",
            "primary_skills": ["sql", "excel", "advanced excel", "data analysis", "power bi", "tableau", "python", "pandas"],
            "secondary_skills": ["statistics", "r", "mysql", "postgresql", "data visualization", "problem solving"],
            "desc": "Extracts insights from business datasets, writes complex SQL queries, and crafts interactive KPI dashboards."
        },
        {
            "id": "big-data",
            "name": "Big Data Engineer",
            "icon": "🗄️",
            "primary_skills": ["apache spark", "hadoop", "sql", "python", "kafka", "scala", "hive", "data pipeline", "etl"],
            "secondary_skills": ["aws", "snowflake", "databricks", "airflow", "postgresql", "docker", "nosql"],
            "desc": "Builds high-throughput ETL data lakes, streaming architectures, and distributed computation engines."
        },
        {
            "id": "cybersecurity",
            "name": "Cybersecurity & InfoSec Analyst",
            "icon": "🛡️",
            "primary_skills": ["network security", "cybersecurity", "linux", "penetration testing", "firewalls", "python", "bash"],
            "secondary_skills": ["vulnerability assessment", "incident response", "siem", "cryptography", "cloud security", "aws", "wireshark"],
            "desc": "Safeguards digital infrastructure, audits attack vectors, and prevents unauthorized system breaches."
        },
        {
            "id": "qa-tester",
            "name": "QA & Automation Testing Engineer",
            "icon": "🔍",
            "primary_skills": ["selenium", "unit testing", "automation testing", "python", "java", "jira", "git", "rest api"],
            "secondary_skills": ["cypress", "postman", "agile", "scrum", "ci/cd", "sql", "regression testing", "pytest"],
            "desc": "Engineers regression suites, test automation harnesses, API validations, and software reliability tests."
        },
        {
            "id": "mobile-dev",
            "name": "Mobile App Developer (iOS / Android)",
            "icon": "📱",
            "primary_skills": ["flutter", "react native", "swift", "kotlin", "dart", "mobile development", "git", "rest api"],
            "secondary_skills": ["android", "ios", "firebase", "typescript", "unit testing", "sqlite", "app store"],
            "desc": "Builds cross-platform or native mobile apps for iOS and Android devices with offline persistence."
        },
        {
            "id": "network-sysadmin",
            "name": "Network & Systems Administrator",
            "icon": "🌐",
            "primary_skills": ["linux", "windows server", "active directory", "dns", "dhcp", "network security", "bash", "powershell"],
            "secondary_skills": ["vmware", "firewalls", "vpn", "cisco", "troubleshooting", "monitoring", "backup"],
            "desc": "Administers enterprise servers, LAN/WAN topologies, user directory services, and hardware availability."
        },
        {
            "id": "dba",
            "name": "Database Administrator (DBA)",
            "icon": "💾",
            "primary_skills": ["sql", "postgresql", "mysql", "oracle", "database administration", "performance tuning", "indexing", "backup"],
            "secondary_skills": ["mongodb", "redis", "replication", "high availability", "linux", "shell scripting", "etl"],
            "desc": "Optimizes relational and NoSQL storage engines, database sharding, replication clusters, and disaster recovery."
        },
        {
            "id": "ui-ux-dev",
            "name": "UI / UX Designer & Frontend Tech",
            "icon": "🎯",
            "primary_skills": ["figma", "wireframing", "prototyping", "user research", "ui/ux", "html", "css", "tailwind css"],
            "secondary_skills": ["javascript", "react", "adobe xd", "design systems", "usability testing", "responsive design"],
            "desc": "Conducts user journeys, develops design systems, and produces pixel-perfect interactive web interfaces."
        },
        {
            "id": "software-engineer",
            "name": "Software Engineer (Core Systems)",
            "icon": "🚀",
            "primary_skills": ["python", "java", "c++", "c", "data structures", "algorithms", "oop", "sql", "git"],
            "secondary_skills": ["system design", "rest api", "docker", "agile", "unit testing", "linux", "multithreading"],
            "desc": "Applies fundamental computer science, algorithms, memory models, and data structures to build core software."
        }
    ],
    "NON_IT": [
        {
            "id": "ca-finance",
            "name": "Chartered Accountant / Financial Analyst",
            "icon": "💰",
            "primary_skills": ["accounting", "financial modeling", "tally", "excel", "advanced excel", "auditing", "finance", "taxation"],
            "secondary_skills": ["gst", "budgeting", "financial reporting", "payroll", "balance sheet", "communication"],
            "desc": "Manages balance sheets, general ledgers, corporate audits, statutory GST filings, and cashflow modeling."
        },
        {
            "id": "investment-banking",
            "name": "Investment Banking & Equity Research",
            "icon": "📈",
            "primary_skills": ["financial modeling", "valuation", "excel", "advanced excel", "mergers and acquisitions", "dcf", "equity research"],
            "secondary_skills": ["corporate finance", "portfolio management", "presentation", "financial analysis", "market research"],
            "desc": "Conducts DCF valuations, capital structure advisory, M&A due diligence, and equity investment theses."
        },
        {
            "id": "digital-marketing",
            "name": "Digital Marketing & Growth Specialist",
            "icon": "🚀",
            "primary_skills": ["digital marketing", "seo", "social media marketing", "google analytics", "content marketing", "lead generation", "sem"],
            "secondary_skills": ["email marketing", "crm", "copywriting", "meta ads", "google ads", "conversion rate optimization"],
            "desc": "Executes multichannel user acquisition, performance marketing, SEO rank optimization, and ad spend ROI."
        },
        {
            "id": "seo-content",
            "name": "SEO, Content & Social Media Strategist",
            "icon": "✍️",
            "primary_skills": ["seo", "content writing", "social media marketing", "keyword research", "copywriting", "wordpress"],
            "secondary_skills": ["google analytics", "brand management", "content strategy", "on-page seo", "link building"],
            "desc": "Develops organic search growth, editorial calendars, high-ranking articles, and brand social presence."
        },
        {
            "id": "hr-generalist",
            "name": "HR Generalist & Talent Acquisition",
            "icon": "👥",
            "primary_skills": ["human resources", "recruitment", "talent acquisition", "payroll", "employee relations", "communication"],
            "secondary_skills": ["hris", "onboarding", "performance management", "sourcing", "leadership", "compliance"],
            "desc": "Leads recruitment sourcing, interview operations, payroll compliance, and employee satisfaction initiatives."
        },
        {
            "id": "b2b-sales",
            "name": "Corporate B2B Sales & Account Executive",
            "icon": "🤝",
            "primary_skills": ["sales", "lead generation", "crm", "business development", "negotiation", "communication", "cold calling"],
            "secondary_skills": ["client relationship", "market research", "presentation", "closing deals", "pipeline management"],
            "desc": "Manages enterprise B2B sales pipelines, outbound prospect discovery, client pitches, and revenue quota closing."
        },
        {
            "id": "supply-chain",
            "name": "Supply Chain & Logistics Operations Manager",
            "icon": "📦",
            "primary_skills": ["supply chain", "logistics", "inventory management", "procurement", "operations", "excel"],
            "secondary_skills": ["vendor management", "warehouse management", "process improvement", "erp", "shipping"],
            "desc": "Coordinates warehouse throughput, freight logistics, vendor contracts, inventory forecasting, and fulfillment."
        },
        {
            "id": "customer-success",
            "name": "Customer Success & Relationship Specialist",
            "icon": "🎧",
            "primary_skills": ["customer support", "client communication", "problem solving", "crm", "active listening", "troubleshooting"],
            "secondary_skills": ["zendesk", "conflict resolution", "email communication", "ms office", "customer retention"],
            "desc": "Drives client satisfaction, resolves support tickets with empathy, manages renewals, and eliminates churn."
        },
        {
            "id": "business-analyst",
            "name": "Business Analyst (Corporate)",
            "icon": "📋",
            "primary_skills": ["business analysis", "excel", "advanced excel", "data analysis", "process modeling", "stakeholder management"],
            "secondary_skills": ["powerpoint", "project management", "requirements gathering", "communication", "agile"],
            "desc": "Translates organizational challenges into functional specifications, operational diagrams, and executive decks."
        },
        {
            "id": "legal-compliance",
            "name": "Corporate Legal & Compliance Specialist",
            "icon": "⚖️",
            "primary_skills": ["compliance", "contract management", "legal research", "regulatory compliance", "risk assessment"],
            "secondary_skills": ["corporate law", "due diligence", "negotiation", "policy drafting", "audit"],
            "desc": "Reviews commercial contracts, audits statutory policies, manages corporate risk, and guides legal compliance."
        },
        {
            "id": "admin-ops",
            "name": "Executive Administrative & Office Operations",
            "icon": "🏢",
            "primary_skills": ["office management", "ms office", "excel", "powerpoint", "calendar management", "communication"],
            "secondary_skills": ["event planning", "travel arrangements", "vendor coordination", "budgeting", "typing"],
            "desc": "Orchestrates day-to-day facilities, C-level executive scheduling, office procurement, and administrative workflows."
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
    {"name": "database administration", "category": "Databases & Storage", "domain": "IT", "weight": 1.1},
    {"name": "performance tuning", "category": "Databases & Storage", "domain": "IT", "weight": 1.0},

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
    {"name": "windows server", "category": "Systems & Networks", "domain": "IT", "weight": 1.0},
    {"name": "active directory", "category": "Systems & Networks", "domain": "IT", "weight": 1.0},
    {"name": "powershell", "category": "Systems & Networks", "domain": "IT", "weight": 0.9},

    # ------------------ IT: AI, MACHINE LEARNING & GEN-AI ------------------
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
    {"name": "langchain", "category": "Generative AI", "domain": "IT", "weight": 1.2},
    {"name": "rag", "category": "Generative AI", "domain": "IT", "weight": 1.2},
    {"name": "llm", "category": "Generative AI", "domain": "IT", "weight": 1.2},
    {"name": "transformers", "category": "Generative AI", "domain": "IT", "weight": 1.1},
    {"name": "prompt engineering", "category": "Generative AI", "domain": "IT", "weight": 1.0},
    {"name": "openai", "category": "Generative AI", "domain": "IT", "weight": 1.0},
    {"name": "hugging face", "category": "Generative AI", "domain": "IT", "weight": 1.0},
    {"name": "vector database", "category": "Generative AI", "domain": "IT", "weight": 1.0},
    {"name": "mlops", "category": "AI & Data Science", "domain": "IT", "weight": 1.1},
    {"name": "apache spark", "category": "Big Data", "domain": "IT", "weight": 1.2},
    {"name": "hadoop", "category": "Big Data", "domain": "IT", "weight": 1.1},
    {"name": "kafka", "category": "Big Data", "domain": "IT", "weight": 1.1},
    {"name": "etl", "category": "Big Data", "domain": "IT", "weight": 1.0},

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
    {"name": "websockets", "category": "Core CS & Architecture", "domain": "IT", "weight": 0.9},
    {"name": "figma", "category": "UI & Design", "domain": "IT", "weight": 1.0},
    {"name": "ui/ux", "category": "UI & Design", "domain": "IT", "weight": 1.0},

    # ------------------ NON-IT SKILLS ------------------
    {"name": "accounting", "category": "Finance & Accounting", "domain": "NON_IT", "weight": 1.2},
    {"name": "financial modeling", "category": "Finance & Accounting", "domain": "NON_IT", "weight": 1.2},
    {"name": "tally", "category": "Finance & Accounting", "domain": "NON_IT", "weight": 1.1},
    {"name": "auditing", "category": "Finance & Accounting", "domain": "NON_IT", "weight": 1.1},
    {"name": "finance", "category": "Finance & Accounting", "domain": "NON_IT", "weight": 1.1},
    {"name": "taxation", "category": "Finance & Accounting", "domain": "NON_IT", "weight": 1.0},
    {"name": "gst", "category": "Finance & Accounting", "domain": "NON_IT", "weight": 1.0},
    {"name": "valuation", "category": "Finance & Accounting", "domain": "NON_IT", "weight": 1.1},
    {"name": "excel", "category": "Office & Productivity", "domain": "NON_IT", "weight": 1.2},
    {"name": "advanced excel", "category": "Office & Productivity", "domain": "NON_IT", "weight": 1.2},
    {"name": "powerpoint", "category": "Office & Productivity", "domain": "NON_IT", "weight": 0.9},
    {"name": "ms office", "category": "Office & Productivity", "domain": "NON_IT", "weight": 0.9},
    {"name": "digital marketing", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.2},
    {"name": "seo", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.0},
    {"name": "social media marketing", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.0},
    {"name": "content marketing", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.0},
    {"name": "content writing", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.0},
    {"name": "google analytics", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.0},
    {"name": "sem", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.0},
    {"name": "copywriting", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.0},
    {"name": "sales", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.1},
    {"name": "lead generation", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.0},
    {"name": "business development", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.1},
    {"name": "negotiation", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.0},
    {"name": "cold calling", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 0.9},
    {"name": "crm", "category": "Marketing & Sales", "domain": "NON_IT", "weight": 1.0},
    {"name": "human resources", "category": "HR & Management", "domain": "NON_IT", "weight": 1.1},
    {"name": "recruitment", "category": "HR & Management", "domain": "NON_IT", "weight": 1.0},
    {"name": "talent acquisition", "category": "HR & Management", "domain": "NON_IT", "weight": 1.1},
    {"name": "payroll", "category": "HR & Management", "domain": "NON_IT", "weight": 1.0},
    {"name": "employee relations", "category": "HR & Management", "domain": "NON_IT", "weight": 1.0},
    {"name": "supply chain", "category": "Operations & Logistics", "domain": "NON_IT", "weight": 1.0},
    {"name": "operations", "category": "Operations & Logistics", "domain": "NON_IT", "weight": 1.0},
    {"name": "inventory management", "category": "Operations & Logistics", "domain": "NON_IT", "weight": 1.0},
    {"name": "logistics", "category": "Operations & Logistics", "domain": "NON_IT", "weight": 1.0},
    {"name": "procurement", "category": "Operations & Logistics", "domain": "NON_IT", "weight": 1.0},
    {"name": "communication", "category": "Core Professional Skills", "domain": "NON_IT", "weight": 1.1},
    {"name": "leadership", "category": "Core Professional Skills", "domain": "NON_IT", "weight": 1.0},
    {"name": "project management", "category": "Core Professional Skills", "domain": "NON_IT", "weight": 1.1},
    {"name": "problem solving", "category": "Core Professional Skills", "domain": "NON_IT", "weight": 1.0},
    {"name": "customer support", "category": "Core Professional Skills", "domain": "NON_IT", "weight": 1.0},
    {"name": "business analysis", "category": "Business Analysis", "domain": "NON_IT", "weight": 1.1},
    {"name": "compliance", "category": "Legal & Corporate", "domain": "NON_IT", "weight": 1.0},
    {"name": "contract management", "category": "Legal & Corporate", "domain": "NON_IT", "weight": 1.0},
]
