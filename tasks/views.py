from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
tasks=['read a book','take a shower','go to the shop', 'sleep']

def task(request):
    result=''
    for i in tasks:
        result+=i+'<br>'
    return HttpResponse(result)
def about(request):
    return HttpResponse('This is my todo app!')

def home(request):
    return render(request,'tasks/home.html')