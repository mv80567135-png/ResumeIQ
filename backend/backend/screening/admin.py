from django.contrib import admin
from .models import Resume, Skill, AIEngineStats

@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ('id', 'file_name', 'job_type', 'score', 'eligibility_status', 'created_at')
    list_filter = ('job_type', 'eligibility_status', 'created_at')
    search_fields = ('file_name', 'content', 'ai_insights')


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'domain', 'weight', 'frequency_count', 'is_ai_learned', 'last_seen')
    list_filter = ('domain', 'category', 'is_ai_learned')
    search_fields = ('name', 'category')


@admin.register(AIEngineStats)
class AIEngineStatsAdmin(admin.ModelAdmin):
    list_display = ('id', 'total_resumes_analyzed', 'total_skills_known', 'auto_learned_skills_count', 'last_updated')
