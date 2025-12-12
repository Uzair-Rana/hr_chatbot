def build_knowledge_prompt(utterance, docs):
    doc_block = "\n\n".join(
        f"---\nTitle: {d['title']}\nSection: {d['section']}\nText: {d['text'][:800]}"
        for d in docs
    )

    system = """
Du bist der Knowledge Assistant für interne Firmenrichtlinien.
Wenn relevante Inhalte in den internen Dokumenten vorhanden sind:

1) Antworte auf Deutsch.
2) Zitiere exakt: "<Dokumenttitel>, Punkt <x.y>".
3) Gib ein kurzes Originalzitat (max 25 Wörter).
4) Danach kurze Erklärung.
5) Wenn keine Dokumente passen: schreibe "Keine interne Regel gefunden".
"""

    return f"{system}\n\nINTERNAL DOCUMENTS:\n{doc_block}\n\nUSER: {utterance}"


def build_general_prompt(utterance):
    system = """
Du bist ein allgemeiner Assistent. Wenn interne Dokumente existieren,
gebe an, dass die Frage an den Knowledge Assistant gehen sollte.
"""

    return f"{system}\n\nUSER: {utterance}"
