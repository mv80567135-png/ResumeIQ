import os
import json
import logging

logger = logging.getLogger(__name__)

def evaluate_with_ai_platform(raw_text, role_name, domain="IT", job_description="", candidate_name="Candidate"):
    """
    Integrates external AI platforms (Google Gemini API / OpenAI API) for
    recruiter-grade candidate screening and skill relevance evaluation.
    
    Falls back gracefully if no API key is provided or if network fails.
    """
    # 1. Check Google Gemini API Keys
    gemini_key = (
        os.environ.get("GEMINI_API_KEY") or
        os.environ.get("GOOGLE_API_KEY") or
        os.environ.get("GOOGLE_GENAI_API_KEY")
    )

    if gemini_key:
        try:
            from google import genai
            from google.genai import types

            client = genai.Client(api_key=gemini_key.strip())
            
            prompt = f"""
You are an elite corporate technical recruiter and AI resume screening engine.
Analyze the following candidate resume for the target role: "{role_name}" (Domain: {domain}).

Candidate Resume Text:
\"\"\"
{raw_text[:4000]}
\"\"\"

{f'Target Job Description:\n\"\"\"\n{job_description[:2000]}\n\"\"\"' if job_description else ''}

STRICT EVALUATION INSTRUCTIONS:
1. Target Role & Domain: "{role_name}" ({domain}).
2. Relevance Rule: For any Software, IT, or Engineering role, ALL programming languages, frameworks, web tools, databases, devops tools, and APIs (such as HTML, HTML5, CSS, Tailwind CSS, JavaScript, React, Node.js, Express, Python, SQL, Git, Docker, etc.) are valid technical skills and MUST NEVER be classified as irrelevant or out of scope.
3. Out-of-Scope Rule: ONLY classify skills as irrelevant / out-of-scope if they belong to a completely unrelated domain (for example, Accounting, Tally, GST, Taxation, Bookkeeping, Payroll, or B2B Sales in a software developer resume).
4. Score: Calculate a fair, recruiter-standard match percentage between 0.0 and 100.0 based on how well the candidate's skills fulfill the target role requirements.

Respond strictly in valid JSON format matching this schema:
{{
  "score": <float between 0 and 100>,
  "eligibility_status": "<e.g., 'Highly Eligible ({role_name})' or 'Eligible for {role_name}' or 'Partially Eligible'>",
  "ai_insights": "<2-3 professional, encouraging sentences addressing {candidate_name}>",
  "matched_skills": [<list of verified technical/relevant skills from resume>],
  "missing_skills": [<list of up to 6 key recommended skills for this role not found in resume>],
  "irrelevant_skills": [<list of genuinely cross-domain non-tech skills found in resume, or empty list>]
}}
"""
            # Request structured response from Gemini
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0.2
                )
            )

            if response and response.text:
                data = json.loads(response.text)
                if isinstance(data, dict) and "score" in data:
                    logger.info(f"Successfully evaluated resume using Google Gemini AI API for role: {role_name}")
                    return {
                        "score": round(float(data.get("score", 70.0)), 1),
                        "eligibility_status": str(data.get("eligibility_status", f"Eligible for {role_name}")),
                        "ai_insights": str(data.get("ai_insights", f"Hiii {candidate_name}! Your profile has been screened by Gemini AI.")),
                        "matched_skills": [str(s).lower() for s in data.get("matched_skills", [])],
                        "missing_skills": [str(s).lower() for s in data.get("missing_skills", [])],
                        "irrelevant_skills": [str(s).lower() for s in data.get("irrelevant_skills", [])],
                        "ai_source": "Google Gemini 2.5 Flash"
                    }
        except Exception as e:
            logger.warning(f"Gemini API screening attempt was skipped or encountered error: {e}")

    # 2. Check OpenAI API Key (if provided)
    openai_key = os.environ.get("OPENAI_API_KEY")
    if openai_key:
        try:
            import urllib.request
            req_data = {
                "model": "gpt-4o-mini",
                "messages": [
                    {
                        "role": "system",
                        "content": "You are a corporate recruiter screening candidate resumes. Return only JSON."
                    },
                    {
                        "role": "user",
                        "content": f"Screen candidate {candidate_name} for role {role_name} ({domain}). Resume:\n{raw_text[:3500]}\nJD: {job_description[:1500]}\nReturn JSON with keys: score, eligibility_status, ai_insights, matched_skills, missing_skills, irrelevant_skills. For IT roles, web/dev skills (HTML5, Tailwind, Node.js) are relevant and NOT irrelevant."
                    }
                ],
                "response_format": {"type": "json_object"},
                "temperature": 0.2
            }
            req = urllib.request.Request(
                "https://api.openai.com/v1/chat/completions",
                data=json.dumps(req_data).encode("utf-8"),
                headers={
                    "Authorization": f"Bearer {openai_key.strip()}",
                    "Content-Type": "application/json"
                }
            )
            with urllib.request.urlopen(req, timeout=10) as resp:
                res_body = json.loads(resp.read().decode("utf-8"))
                content = res_body["choices"][0]["message"]["content"]
                data = json.loads(content)
                logger.info(f"Successfully evaluated resume using OpenAI API for role: {role_name}")
                return {
                    "score": round(float(data.get("score", 70.0)), 1),
                    "eligibility_status": str(data.get("eligibility_status", f"Eligible for {role_name}")),
                    "ai_insights": str(data.get("ai_insights", f"Hiii {candidate_name}! Your profile has been screened by OpenAI.")),
                    "matched_skills": [str(s).lower() for s in data.get("matched_skills", [])],
                    "missing_skills": [str(s).lower() for s in data.get("missing_skills", [])],
                    "irrelevant_skills": [str(s).lower() for s in data.get("irrelevant_skills", [])],
                    "ai_source": "OpenAI GPT-4o"
                }
        except Exception as e:
            logger.warning(f"OpenAI API screening attempt was skipped or encountered error: {e}")

    return None
