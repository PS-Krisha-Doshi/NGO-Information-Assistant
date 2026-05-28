from django.shortcuts import render
from .rag_engine import ask_ai

# Home Page
def home(request):

    return render(request, 'home/index.html')

# Chatbot Page
def chatbot(request):

    answer = ""

    if request.method == "POST":

        question = request.POST.get('question')

        answer = ask_ai(question)

    return render(
        request,
        'home/chatbot.html',
        {'answer': answer}
    )

# About Page
def about(request):

    return render(request, 'home/about.html')

# NGOs Page
def ngos(request):

    return render(request, 'home/ngos.html')

# Contact Page
def contact(request):

    return render(request, 'home/contact.html')