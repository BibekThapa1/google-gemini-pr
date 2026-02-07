from django.shortcuts import render
import os

from apis.models import Question

from django.http import JsonResponse
from django.http import HttpRequest

api_key = os.getenv("GEMINI_API_KEY")

from google import genai

client = genai.Client(api_key=api_key)

def generate_reponse(request: HttpRequest) -> JsonResponse:
    if request.method == "POST":
        prompt = request.POST.get("prompt", "")

        response = client.models.generate_content(
            model="gemini-3-flash-preview", 
            contents=prompt
        )

        question = Question(prompt=prompt, response=response.text)

        question.save()

        return JsonResponse({"response": response.text, "id": question.id, "prompt": question.prompt})