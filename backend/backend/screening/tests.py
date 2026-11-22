from django.test import TestCase
from django.core.files.uploadedfile import SimpleUploadedFile
from rest_framework.test import APIClient
from .models import Resume, Skill, AIEngineStats
from .ai_engine import extract_candidate_name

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

    def test_name_extraction_from_text_and_filename(self):
        text_with_name = "Kishore Kumar\nFull Stack Developer\nkishore@example.com\nSkills: Python, React"
        extracted = extract_candidate_name(text_with_name, "my_resume.pdf")
        self.assertEqual(extracted, "Kishore Kumar")

        text_without_name = "Senior Developer\nSkills: Python, Django"
        extracted_from_file = extract_candidate_name(text_without_name, "Muralitharan_Resume_.pdf")
        self.assertEqual(extracted_from_file, "Muralitharan")

    def test_it_resume_with_role_and_jd(self):
        content = b"Kishore Kumar\nSenior Full Stack Developer with skills in Python, Django, React, PostgreSQL, Docker, AWS, Git and REST API."
        file = SimpleUploadedFile("Kishore_Kumar_Resume.txt", content, content_type="text/plain")
        jd = "Looking for a Full Stack Developer with experience in React, Python, Django, Docker and AWS."
        
        response = self.client.post(
            '/api/screen/',
            {
                'resume': file,
                'job_type': 'IT',
                'role_name': 'Full Stack Developer',
                'job_description': jd
            },
            format='multipart'
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['candidate_name'], "Kishore Kumar")
        self.assertEqual(response.data['role_name'], "Full Stack Developer")
        self.assertIn("python", response.data['matched_skills'])
        self.assertIn("react", response.data['matched_skills'])
        self.assertIsNotNone(response.data['jd_score'])
        self.assertGreater(response.data['jd_score'], 70)
        self.assertIn("Hiii Kishore Kumar", response.data['ai_insights'])
        self.assertEqual(Resume.objects.count(), 1)

    def test_roles_endpoint(self):
        response = self.client.get('/api/roles/')
        self.assertEqual(response.status_code, 200)
        self.assertIn('IT', response.data)
        self.assertIn('NON_IT', response.data)
        self.assertGreater(len(response.data['IT']), 3)

    def test_ai_stats_endpoint(self):
        response = self.client.get('/api/ai-stats/')
        self.assertEqual(response.status_code, 200)
        self.assertIn('total_skills_known', response.data)
        self.assertGreater(response.data['total_skills_known'], 50)

    def test_get_history(self):
        Resume.objects.create(
            candidate_name="Kishore Kumar",
            role_name="Full Stack Developer",
            file_name="test.pdf",
            job_type="IT",
            score=85.0,
            eligibility_status="Eligible"
        )
        response = self.client.get('/api/history/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['candidate_name'], "Kishore Kumar")

    def test_resume_direct_jd_mode(self):
        content = b"Kishore Kumar\nSkills: Python, Django, Docker, AWS, Git"
        file = SimpleUploadedFile("Kishore.txt", content, content_type="text/plain")
        jd = "We need an engineer experienced with Python, Django, Docker, AWS and Kubernetes."

        response = self.client.post(
            '/api/screen/',
            {
                'resume': file,
                'job_type': 'JD',
                'job_description': jd
            },
            format='multipart'
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['candidate_name'], "Kishore Kumar")
        self.assertEqual(response.data['job_type'], "Job Description")
        self.assertIn("python", response.data['matched_skills'])
        self.assertIsNotNone(response.data['jd_score'])
        self.assertGreater(response.data['jd_score'], 50)
