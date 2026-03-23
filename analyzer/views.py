from django.shortcuts import render
from django.http import JsonResponse
from .utils import analyze_sentiment
from .utils import analyze_sentiment
from .utils import predict_sentiment

from django.shortcuts import render
from .utils import analyze_sentiment  # Make sure this function exists

# Home page view
#   # Make sure template exists

def home(request):
    return render(request, "analyzer/home.html")  #
# Sentiment analysis view
def analyze_text(request):
    if request.method == "POST":
        text = request.POST.get("text_input")
        result = analyze_sentiment(text)
        return render(request, "analyzer/home.html", {"result": result})
    return render(request, "analyzer/analyze.html")

def features(request):
    return render(request, "analyzer/features.html")

def about(request):
    return render(request, "analyzer/about.html")

def analyze_text(request):
    if request.method == "POST":
        text = request.POST.get("text_input")
        result = analyze_sentiment(text)
        return render(request, "analyzer/home.html", {"result": result})
    return render(request, "analyzer/analyze.html")

