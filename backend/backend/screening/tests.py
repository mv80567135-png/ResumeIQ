from django.test import TestCase
from django.core.files.uploadedfile import SimpleUploadedFile
from rest_framework.test import APIClient
from .models import Resume, Skill, AIEngineStats

class ScreeningAPITests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_missing_file_returns_400(self):
        response = self.client.post('/api/screen/', {'job_type': 'IT'})
        self.assertEqual(response.status_code, 400)
        self.assertIn('error', response.data)

    def test_unsupported_file_type_returns_400(self):
        file = SimpleUploadedFile("test.exe", b"binary content", content_type="application/octet-stream")
        response = self.client.post('/api/screen/', {'resume': file, 'job_type': 'IT'}, format='multipart')
        self.assertEqual(response.status_code, 400)
        self.assertIn('Unsupported file format', response.data['error'])

    def test_it_resume_multi_pillar_evaluation(self):
        content = b"Senior software engineer with skills in Python, Django, PostgreSQL, Docker, AWS, Git and REST API."
        file = SimpleUploadedFile("resume.txt", content, content_type="text/plain")
        response = self.client.post('/api/screen/', {'resume': file, 'job_type': 'IT'}, format='multipart')

        self.assertEqual(response.status_code, 200)
        self.assertIn("python", response.data['matched_skills'])
        self.assertIn("django", response.data['matched_skills'])
        self.assertIn("eligibility_status", response.data)
        self.assertIn("ai_insights", response.data)
        self.assertGreater(response.data['score'], 50)
        self.assertEqual(Resume.objects.count(), 1)

    def test_ai_stats_endpoint(self):
        response = self.client.get('/api/ai-stats/')
        self.assertEqual(response.status_code, 200)
        self.assertIn('total_skills_known', response.data)
        self.assertGreater(response.data['total_skills_known'], 50)

    def test_get_history(self):
        Resume.objects.create(file_name="test.pdf", job_type="IT", score=85.0, eligibility_status="Eligible")
        response = self.client.get('/api/history/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
