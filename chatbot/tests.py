from django.test import TestCase
from django.urls import reverse
from django.test import Client
from chatbot.models import Document


class ChatbotTestCase(TestCase):

    def setUp(self):
        # Create a sample document (to simulate internal policy)
        Document.objects.create(
            title="Mitarbeiterhandbuch",
            section="5.11",
            text="Zuschuss für Computerarbeitsplatzbrille: Das Unternehmen übernimmt einen Zuschuss..."
        )
        self.client = Client()

    def test_general_query(self):
        """Test general query should route to generalist agent."""
        response = self.client.post(
            "/api/chat/",
            data={"query": "Hallo, wie geht es dir?"},
            content_type="application/json"
        )
        data = response.json()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(data["agent"], "generalist")

    def test_policy_query_routed_to_knowledge_agent(self):
        """Test that policy related queries route to knowledge_assistant."""
        response = self.client.post(
            "/api/chat/",
            data={"query": "wo kann ich eine PC brille beantragen"},
            content_type="application/json"
        )
        data = response.json()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(data["agent"], "knowledge_assistant")
        self.assertTrue(len(data["docs"]) > 0)

    def test_retrieval_contains_section_511(self):
        """Ensure retrieval returns the correct document."""
        response = self.client.post(
            "/api/chat/",
            data={"query": "Ich brauche eine Computerarbeitsplatzbrille"},
            content_type="application/json"
        )
        data = response.json()

        doc_titles = [d["title"] for d in data["docs"]]

        self.assertIn("Mitarbeiterhandbuch", doc_titles)

    def test_api_returns_json(self):
        """API should always return a JSON response."""
        response = self.client.post(
            "/api/chat/",
            data={"query": "was ist eine pc brille"},
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/json")
