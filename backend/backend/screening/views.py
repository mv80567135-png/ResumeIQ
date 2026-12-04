import os
import re
from PyPDF2 import PdfReader
from docx import Document
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Resume, Skill, AIEngineStats
from .serializers import ResumeSerializer, AIEngineStatsSerializer
from .ai_engine import evaluate_resume, seed_skills_if_empty
from .skills_data import JOB_ROLES

def extract_text_from_file(uploaded_file):
    """
    Safely extract plain text from PDF, DOCX, or TXT file.
    """
    filename = uploaded_file.name.lower()
    text = ""

    if filename.endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + " "

    elif filename.endswith(".docx"):
        doc = Document(uploaded_file)
        for para in doc.paragraphs:
            if para.text:
                text += para.text + " "

    elif filename.endswith(".txt"):
        text = uploaded_file.read().decode("utf-8", errors="ignore")

    else:
        raise ValueError("Unsupported file format. Please upload a PDF, DOCX, or TXT file.")

    return text.strip()


@api_view(['POST'])
def screen_resume(request):
    uploaded_file = request.FILES.get("resume")
    job_type = request.data.get("job_type", "IT")
    role_name = request.data.get("role_name", "")
    job_description = request.data.get("job_description", "")
    device_id = (request.headers.get("X-Device-Id") or request.data.get("device_id") or "").strip()[:64]

    if not uploaded_file:
        return Response(
            {"error": "Please select and upload a resume file."},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Validate file size (10MB limit)
    if uploaded_file.size > 10 * 1024 * 1024:
        return Response(
            {"error": "File size exceeds 10MB limit. Please upload a smaller file."},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Extract text safely
    try:
        raw_text = extract_text_from_file(uploaded_file)
    except ValueError as ve:
        return Response({"error": str(ve)}, status=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response(
            {"error": f"Failed to parse resume: {str(e)}"},
            status=status.HTTP_400_BAD_REQUEST
        )

    if not raw_text:
        return Response(
            {"error": "Could not extract any readable text from the uploaded document. If it is an image-only scan, please provide a text-based PDF/DOCX."},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Evaluate resume through the AI Learning & Role Evaluation Engine
    eval_result = evaluate_resume(
        raw_text=raw_text,
        job_type=job_type,
        role_name=role_name,
        job_description=job_description,
        file_name=uploaded_file.name
    )

    if str(job_type).strip().upper() in ["JD", "JOB_DESCRIPTION"]:
        domain_label = "Job Description"
    else:
        domain_label = "IT" if str(job_type).strip().upper() in ["IT", "SOFTWARE", "TECH"] else "Non-IT"

    # Save to database
    resume_record = Resume.objects.create(
        candidate_name=eval_result["candidate_name"],
        file_name=uploaded_file.name,
        device_id=device_id,
        job_type=domain_label,
        role_name=eval_result["role_name"],
        score=eval_result["score"],
        eligibility_status=eval_result["eligibility_status"],
        matched_skills=eval_result["matched_skills"],
        missing_skills=eval_result["missing_skills"],
        irrelevant_skills=eval_result.get("irrelevant_skills", []),
        category_breakdown=eval_result["category_breakdown"],
        ai_insights=eval_result["ai_insights"],
        job_description=eval_result["job_description"],
        jd_score=eval_result["jd_score"],
        jd_matched_skills=eval_result["jd_matched_skills"],
        jd_missing_skills=eval_result["jd_missing_skills"],
        content=raw_text[:5000]
    )

    return Response({
        "id": resume_record.id,
        "candidate_name": eval_result["candidate_name"],
        "file_name": uploaded_file.name,
        "job_type": domain_label,
        "role_name": eval_result["role_name"],
        "score": eval_result["score"],
        "eligibility_status": eval_result["eligibility_status"],
        "matched_skills": eval_result["matched_skills"],
        "missing_skills": eval_result["missing_skills"],
        "irrelevant_skills": eval_result.get("irrelevant_skills", []),
        "category_breakdown": eval_result["category_breakdown"],
        "ai_insights": eval_result["ai_insights"],
        "job_description": eval_result["job_description"],
        "jd_score": eval_result["jd_score"],
        "jd_matched_skills": eval_result["jd_matched_skills"],
        "jd_missing_skills": eval_result["jd_missing_skills"],
        "all_roles_evaluations": eval_result.get("all_roles_evaluations", {}),
        "newly_discovered_skills": eval_result["newly_discovered_skills"],
        "total_skills_known": eval_result["total_skills_known"],
        "ai_learned_count": eval_result["ai_learned_count"],
        "total_resumes_trained": eval_result["total_resumes_trained"],
        "total_jds_learned": eval_result["total_jds_learned"]
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
def get_job_roles(request):
    """
    Returns available job roles grouped by IT and NON_IT.
    """
    return Response(JOB_ROLES, status=status.HTTP_200_OK)


@api_view(['GET'])
def get_ai_stats(request):
    """
    Get real-time statistics of the AI Knowledge Base & Auto-Learned Skills.
    """
    seed_skills_if_empty()
    stats, _ = AIEngineStats.objects.get_or_create(id=1)
    stats.total_skills_known = Skill.objects.count()
    stats.auto_learned_skills_count = Skill.objects.filter(is_ai_learned=True).count()
    stats.save()

    recent_learned = list(Skill.objects.filter(is_ai_learned=True).order_by('-created_at').values_list('name', flat=True)[:10])

    return Response({
        "total_resumes_analyzed": stats.total_resumes_analyzed,
        "total_skills_known": stats.total_skills_known,
        "auto_learned_skills_count": stats.auto_learned_skills_count,
        "total_jds_learned": stats.total_jds_learned,
        "recent_learned_skills": recent_learned
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
def get_history(request):
    """
    Retrieve recently analyzed resumes for this specific individual device.
    """
    device_id = (request.headers.get("X-Device-Id") or request.GET.get("device_id") or "").strip()[:64]
    resumes = Resume.objects.filter(device_id=device_id).order_by('-created_at')[:25]
    serializer = ResumeSerializer(resumes, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['DELETE'])
def clear_history(request):
    """
    Clear analysis history for this specific device only.
    """
    device_id = (request.headers.get("X-Device-Id") or request.data.get("device_id") or "").strip()[:64]
    Resume.objects.filter(device_id=device_id).delete()
    return Response({"message": "History cleared successfully."}, status=status.HTTP_200_OK)


@api_view(['GET', 'HEAD'])
def health_check(request):
    """Lightweight keep-alive endpoint for uptime monitors."""
    return Response({"status": "ok"}, status=status.HTTP_200_OK)
