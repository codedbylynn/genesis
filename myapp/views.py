from django.shortcuts import render
from myapp.models import *
# Create your views here.
def details(request):
    return render(request, 'blog-details.html')
def blog(request):
    return render(request, 'blog.html')
def home(request):
    return render(request, 'index.html')
def portfolio(request):
      return render(request, 'portfolio-details.html')
def services(request):
    return render(request, 'service-details.html')
def starter(request):
    return render(request, 'starter-page.html')

def home(request):
    if request.method == 'POST':
        myContact = Contact(
            name= request.POST['name'],
            email= request.POST['email'],
            subject= request.POST['subject'],
            message= request.POST['message']
        )
        myContact.save()
        return render(request, 'index.html')
    else:
        return render(request, 'index.html')
    

def show(request):
    all = Contact.objects.all()
    return render(request, 'show.html', {'all' : all})