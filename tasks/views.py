from django.http import HttpResponse
from django.shortcuts import render
from .models import Task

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
    tasks=Task.objects.all()
    count=len(tasks)
    return render(request,'tasks/home.html',{'count':count ,'tasks':tasks})