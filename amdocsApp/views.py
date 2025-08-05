from django.shortcuts import render,HttpResponse

def index(request):
    return HttpResponse('this is home page')
def contact(request):
    return HttpResponse('this is contact me page')

# Create your views here.
