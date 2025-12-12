from .models import Document

def retrieve_topk(query, k=5):
    """
    This is a placeholder until we integrate embeddings.
    Right now it returns all documents (you will replace with real vector search).
    """
    docs = list(Document.objects.all()[:k])
    return [
        {
            "id": d.id,
            "title": d.title,
            "section": d.section,
            "text": d.text,
            "score": 1.0   # mock score
        }
        for d in docs
    ]
