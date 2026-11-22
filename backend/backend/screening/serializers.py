from rest_framework import serializers
from .models import Resume, Skill, AIEngineStats

class ResumeSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S", read_only=True)

    class Meta:
        model = Resume
        fields = [
            'id',
            'candidate_name',
            'file_name',
            'job_type',
            'role_name',
            'score',
            'eligibility_status',
            'matched_skills',
            'missing_skills',
            'irrelevant_skills',
            'category_breakdown',
            'ai_insights',
            'job_description',
            'jd_score',
            'jd_matched_skills',
            'jd_missing_skills',
            'created_at',
        ]


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ['id', 'name', 'category', 'domain', 'frequency_count', 'is_ai_learned']


class AIEngineStatsSerializer(serializers.ModelSerializer):
    class Meta:
        model = AIEngineStats
        fields = [
            'total_resumes_analyzed',
            'total_skills_known',
            'auto_learned_skills_count',
            'total_jds_learned',
            'last_updated'
        ]
