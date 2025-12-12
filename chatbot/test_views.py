from django.test import TestCase, Client
import json
import os

class ChatbotAPITestCase(TestCase):
    def setUp(self):
        self.client = Client()
        # Make sure these environment variables are set correctly for the test
        os.environ["LANGFUSE_PUBLIC_KEY"] = "pk-lf-c31c7388-f004-4ef5-a6d2-12fb51b24f27"
        os.environ["LANGFUSE_SECRET_KEY"] = "YOUR_SECRET_KEY"
        os.environ["LANGFUSE_HOST"] = "https://cloud.langfuse.com"

    def test_chatbot_response(self):
        """
        Test the chatbot API to ensure it returns a valid response.
        """
        query = {"query": "Hello, how can I apply for leave?"}
        response = self.client.post(
            "/api/chat/",
            data=json.dumps(query),
            content_type="application/json"
        )

        # Check status code
        self.assertEqual(response.status_code, 200)

        # Parse JSON response
        data = json.loads(response.content)

        # Check if keys exist in response
        self.assertIn("answer", data)
        self.assertIn("agent", data)
        self.assertIn("docs", data)

        # Optionally, print response (for manual verification)
        print("Chatbot response:", data)
