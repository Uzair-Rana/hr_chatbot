from django.db import models
from django.utils import timezone

class Document(models.Model):
    title = models.CharField(max_length=255)
    section = models.CharField(max_length=64, blank=True, null=True)  # e.g., "5.11"
    text = models.TextField()
    language = models.CharField(max_length=8, default="de")
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.title} (Section {self.section})"


class QueryLog(models.Model):
    user_query = models.TextField()
    chosen_agent = models.CharField(max_length=64)
    router_reason = models.TextField(null=True, blank=True)
    retrieved_docs = models.JSONField(null=True, blank=True)  # list of docs returned
    response_text = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Query: {self.user_query[:40]}..."
