from django.db import models
from django.utils import timezone

class Skill(models.Model):
    name = models.CharField(max_length=120, unique=True)
    category = models.CharField(max_length=100, default='General Tech')
    domain = models.CharField(max_length=50, default='IT')
    weight = models.FloatField(default=1.0)
    is_ai_learned = models.BooleanField(default=False)
    frequency_count = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    last_seen = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-frequency_count', 'name']

    def __str__(self):
        source = "AI-Learned" if self.is_ai_learned else "Core"
        return f"{self.name} ({self.category} - {source})"


class Resume(models.Model):
    candidate_name = models.CharField(max_length=150, blank=True, default='Candidate')
    file_name = models.CharField(max_length=255, blank=True, default='')
    device_id = models.CharField(max_length=64, db_index=True, blank=True, default='')
    job_type = models.CharField(max_length=50, default='IT')
    role_name = models.CharField(max_length=100, blank=True, default='Software Engineer')
    score = models.FloatField(default=0.0)
    eligibility_status = models.CharField(max_length=100, default='Eligible')
    matched_skills = models.JSONField(default=list, blank=True)
    missing_skills = models.JSONField(default=list, blank=True)
    irrelevant_skills = models.JSONField(default=list, blank=True)
    category_breakdown = models.JSONField(default=dict, blank=True)
    ai_insights = models.TextField(blank=True, default='')
    job_description = models.TextField(blank=True, default='')
    jd_score = models.FloatField(null=True, blank=True)
    jd_matched_skills = models.JSONField(default=list, blank=True)
    jd_missing_skills = models.JSONField(default=list, blank=True)
    content = models.TextField(blank=True, default='')
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.candidate_name} - {self.role_name} ({self.score}%) [{self.eligibility_status}]"


class AIEngineStats(models.Model):
    total_resumes_analyzed = models.IntegerField(default=0)
    total_skills_known = models.IntegerField(default=0)
    auto_learned_skills_count = models.IntegerField(default=0)
    total_jds_learned = models.IntegerField(default=0)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"AI Stats: {self.total_resumes_analyzed} resumes, {self.total_skills_known} skills ({self.auto_learned_skills_count} learned)"
