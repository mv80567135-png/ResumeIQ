from django.urls import path
from .views import screen_resume, get_history, clear_history, get_ai_stats, get_job_roles, health_check

urlpatterns = [
    path('health/', health_check, name='health_check'),
    path('screen/', screen_resume, name='screen_resume'),
    path('roles/', get_job_roles, name='get_job_roles'),
    path('history/', get_history, name='get_history'),
    path('history/clear/', clear_history, name='clear_history'),
    path('ai-stats/', get_ai_stats, name='get_ai_stats'),
]
