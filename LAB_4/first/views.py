from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def home(request):
    # return HttpResponse("hello world");  generating response through view->home function,
    # return render(request,'hello.html'); generating response through hello.html
    return render(request,'cal.html');     #standard calculator web page through templates

def form_submit(request):
    num1=int(request.POST.get("num1"))
    num2=int(request.POST.get("num2"))
    op=request.POST.get("op")

    
    result=num1+num2

    return render(request,"cal.html",{"result":result})
