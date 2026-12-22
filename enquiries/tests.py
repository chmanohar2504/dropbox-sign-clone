from django.test import Client, TestCase
from django.urls import reverse

from .models import ContactEnquiry, DemoEnquiry, TrialSignup


class DemoEnquiryWorkflowTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.valid_payload = {
            "first_name": "Aarav",
            "last_name": "Sharma",
            "email": "aarav.sharma@example.com",
            "phone": "+91 98765 43210",
            "country": "India",
            "potential_users": "6-20",
            "message": "We would like a walkthrough of Dropbox Sign templates and API.",
        }

    def test_homepage_renders_successfully(self):
        response = self.client.get(reverse("enquiries:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Get a demo")
        self.assertContains(response, "Start a 30-day free trial")
        self.assertContains(
            response,
            "A Dropbox Sign specialist will walk through your requirements and tailor a demo to your needs.",
        )

    def test_signup_portal_renders_required_content(self):
        response = self.client.get(reverse("enquiries:signup"))
        self.assertEqual(response.status_code, 200)
        for text in [
            "Sign up to Dropbox",
            "Sign up with Google",
            "First Name",
            "Surname",
            "Agree and sign up",
            "All login options",
            "5 templates",
            "Data validation",
            "Signer fields",
            "Template links",
            "Unlimited signatures",
        ]:
            self.assertContains(response, text)

    def test_valid_ajax_demo_submission_saves_to_db(self):
        response = self.client.post(
            reverse("enquiries:submit_demo"),
            data=self.valid_payload,
            HTTP_X_REQUESTED_WITH="XMLHttpRequest",
        )
        self.assertEqual(response.status_code, 201)
        data = response.json()
        self.assertTrue(data["success"])
        self.assertEqual(DemoEnquiry.objects.count(), 1)
        saved = DemoEnquiry.objects.first()
        self.assertEqual(saved.email, "aarav.sharma@example.com")
        self.assertEqual(saved.country, "India")

    def test_invalid_ajax_demo_submission_returns_errors(self):
        invalid_payload = {
            "first_name": "A",
            "last_name": "",
            "email": "not-an-email",
            "phone": "123",
            "country": "",
            "potential_users": "",
            "message": "Hi",
        }
        response = self.client.post(
            reverse("enquiries:submit_demo"),
            data=invalid_payload,
            HTTP_X_REQUESTED_WITH="XMLHttpRequest",
        )
        self.assertEqual(response.status_code, 400)
        data = response.json()
        self.assertFalse(data["success"])
        self.assertIn("errors", data)
        for field in ["first_name", "last_name", "email", "phone", "country", "potential_users", "message"]:
            self.assertIn(field, data["errors"])
        self.assertEqual(DemoEnquiry.objects.count(), 0)

    def test_api_enquiries_returns_json(self):
        DemoEnquiry.objects.create(**self.valid_payload)
        response = self.client.get(reverse("enquiries:api_enquiries"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/json")
        data = response.json()
        self.assertEqual(data["count"], 1)
        self.assertEqual(len(data["enquiries"]), 1)
        self.assertEqual(data["enquiries"][0]["first_name"], "Aarav")
        self.assertEqual(data["enquiries"][0]["potential_users"], "6-20")

    def test_api_enquiries_rejects_post(self):
        response = self.client.post(reverse("enquiries:api_enquiries"), data=self.valid_payload)
        self.assertEqual(response.status_code, 405)

    def test_admin_requires_auth_and_registers_model(self):
        from django.contrib import admin

        self.assertIn(DemoEnquiry, admin.site._registry)
        self.assertIn(ContactEnquiry, admin.site._registry)
        response = self.client.get("/admin/enquiries/demoenquiry/")
        self.assertEqual(response.status_code, 302)


class ContactEnquiryWorkflowTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.valid_payload = {
            "first_name": "Riya",
            "last_name": "Patel",
            "email": "riya.patel@example.com",
            "company": "Acme Corp",
            "phone": "+91 98765 11223",
            "country": "India",
            "potential_users": "21-50",
            "message": "I would like details about your business services.",
        }

    def test_contact_page_renders_form_fields(self):
        response = self.client.get(reverse("enquiries:contact"))
        self.assertEqual(response.status_code, 200)
        for text in [
            "Compliance-grade eSignature your security team will sign off on",
            "Get a demo",
            "Accepted payment methods",
            "English (United States)",
        ]:
            self.assertContains(response, text)

    def test_valid_contact_submission_saves_and_shows_success_message(self):
        response = self.client.post(
            reverse("enquiries:contact"),
            data=self.valid_payload,
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Your demo request has been submitted.")
        self.assertEqual(DemoEnquiry.objects.count(), 1)
        saved = DemoEnquiry.objects.first()
        self.assertEqual(saved.first_name, "Riya")
        self.assertEqual(saved.company, "Acme Corp")

    def test_invalid_contact_submission_does_not_save(self):
        response = self.client.post(
            reverse("enquiries:contact"),
            data={
                "first_name": "R",
                "last_name": "",
                "email": "bad-email",
                "phone": "123",
                "country": "",
                "potential_users": "",
                "message": "Hi",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(DemoEnquiry.objects.count(), 0)
        self.assertContains(response, "Please correct the highlighted fields")

    def test_contact_enquiries_api_returns_json(self):
        ContactEnquiry.objects.create(
            name="Riya Patel",
            email="riya.patel@example.com",
            phone_number="+91 98765 11223",
            message="I would like details about your business services.",
        )
        response = self.client.get(reverse("enquiries:api_contact_enquiries"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/json")
        data = response.json()
        self.assertEqual(data["count"], 1)
        self.assertEqual(data["enquiries"][0]["name"], "Riya Patel")
        self.assertEqual(data["enquiries"][0]["email"], "riya.patel@example.com")


class TrialSignupWorkflowTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_valid_trial_signup_saves_to_db(self):
        response = self.client.post(
            reverse("enquiries:signup"),
            data={
                "email": "neha.kapoor@example.com",
                "first_name": "Neha",
                "surname": "Kapoor",
                "marketing_opt_in": "on",
            },
            HTTP_X_REQUESTED_WITH="XMLHttpRequest",
        )
        self.assertEqual(response.status_code, 201)
        data = response.json()
        self.assertTrue(data["success"])
        self.assertEqual(TrialSignup.objects.count(), 1)
        saved = TrialSignup.objects.first()
        self.assertEqual(saved.email, "neha.kapoor@example.com")
        self.assertTrue(saved.marketing_opt_in)

    def test_invalid_trial_signup_returns_errors(self):
        response = self.client.post(
            reverse("enquiries:signup"),
            data={
                "email": "invalid-email",
                "first_name": "N",
                "surname": "",
            },
            HTTP_X_REQUESTED_WITH="XMLHttpRequest",
        )
        self.assertEqual(response.status_code, 400)
        self.assertEqual(TrialSignup.objects.count(), 0)

    def test_signups_api_returns_json(self):
        TrialSignup.objects.create(
            email="neha.kapoor@example.com",
            first_name="Neha",
            surname="Kapoor",
            marketing_opt_in=False,
        )
        response = self.client.get(reverse("enquiries:api_signups"))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["count"], 1)
        self.assertEqual(data["signups"][0]["email"], "neha.kapoor@example.com")
