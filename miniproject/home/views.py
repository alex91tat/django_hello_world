from django.shortcuts import render
from .models import Message

# Create your views here.
def index(request):
    message = Message.objects.first()
    return render(request, "index.html", {"message" : message})