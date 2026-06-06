from django.shortcuts import render
from textblob import TextBlob

def home(request):

    result = ""

    if request.method == "POST":

        text = request.POST.get("text")

        analysis = TextBlob(text)

        polarity = analysis.sentiment.polarity

        if polarity > 0:
            result = "Positive 😊"

        elif polarity < 0:
            result = "Negative 😞"

        else:
            result = "Neutral 😐"

    return render(request, 'home.html', {'result': result})
