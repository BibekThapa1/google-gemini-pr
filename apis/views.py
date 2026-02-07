from django.shortcuts import render
import os
from django.views.decorators.csrf import csrf_exempt
from apis.models import Question
import json

from django.http import JsonResponse
from django.http import HttpRequest

api_key = os.getenv("GEMINI_API_KEY")

from google import genai

client = genai.Client(api_key=api_key)

@csrf_exempt
def generate_reponse(request: HttpRequest) -> JsonResponse:
    if request.method == "POST":
        print(request.POST)
        data = json.loads(request.body)
        
        print(data)
        prompt = data.get("prompt", "")

        print(f"Received prompt: {prompt}")
        response = client.models.generate_content(
            model="gemini-3-flash-preview", 
            contents=prompt
        )

        print(response)
        question = Question(prompt=prompt, response=response.text)

        question.save()

        return JsonResponse({"response": response.text, "id": question.id, "prompt": question.prompt})
        # return JsonResponse({"response": "This is a dummy response", "id": 1, "prompt": prompt})