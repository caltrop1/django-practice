from django.shortcuts import render
from django.http import HttpResponse
from django.views import View
from .forms import newForm
# Create your views here.
# We have funciton based and class based views. We will use both here.

def fun_req(request):
    return HttpResponse("This is a function based view.")

class class_req(View):
    def get(self, request):
        return HttpResponse("This is a class based view.")
def home(request):
    form = newForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return HttpResponse("Success")
    return render(request, "index.html", {'form' : form})