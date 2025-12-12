from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
import os

from langfuse import Langfuse

from .router import route
from .retrieval import retrieve_topk
from .models import QueryLog
from .prompt_utils import build_knowledge_prompt, build_general_prompt

def LLM_API_CALL(prompt):
    return f"[FAKE LLM RESPONSE]\nPROMPT:\n{prompt[:300]}..."

@csrf_exempt
def chatbot_api(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST request required"}, status=400)

    data = json.loads(request.body)
    utterance = data.get("query", "")

    # ---------------------
    # Step 0: Initialize Langfuse
    # ---------------------
    langfuse = Langfuse(
        public_key=os.environ.get("LANGFUSE_PUBLIC_KEY"),  # only public key
        host="https://api.langfuse.com"                    # default host
    )
    trace = langfuse.trace(
        name="chatbot-query",
        user_id="test-user"
    )
    trace.log_input(utterance)

    # ---------------------
    # Step 1: Routing
    # ---------------------
    intent_probs = {"policy_lookup": 0.0}  # placeholder
    agent, meta = route(utterance, intent_probs)

    # ---------------------
    # Step 2: Document retrieval if knowledge_assistant
    # ---------------------
    docs = []
    if agent == "knowledge_assistant":
        docs = retrieve_topk(utterance)

    # ---------------------
    # Step 3: Build prompt
    # ---------------------
    if agent == "knowledge_assistant":
        prompt = build_knowledge_prompt(utterance, docs)
    else:
        prompt = build_general_prompt(utterance)

    # ---------------------
    # Step 4: LLM call
    # ---------------------
    response = LLM_API_CALL(prompt)

    # ---------------------
    # Step 5: Save query log in DB
    # ---------------------
    QueryLog.objects.create(
        user_query=utterance,
        chosen_agent=agent,
        router_reason=json.dumps(meta),
        retrieved_docs=docs,
        response_text=response,
    )

    # ---------------------
    # Step 6: Log to Langfuse
    # ---------------------
    trace.log_output({
        "answer": response,
        "agent": agent,
        "docs": docs
    })
    trace.end()

    # ---------------------
    # Step 7: Return response
    # ---------------------
    return JsonResponse({
        "answer": response,
        "agent": agent,
        "docs": docs
    })
