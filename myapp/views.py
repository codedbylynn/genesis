from django.shortcuts import render,redirect, get_object_or_404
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


def delete(request, id):
    myContact = Contact.objects.get(id=id)
    myContact.delete()
    return redirect('/show')


def edit(request, id):
    editContact = get_object_or_404(Contact, id=id)

    if request.method == 'POST':
        editContact.name = request.POST['name']
        editContact.email = request.POST['email']
        editContact.subject = request.POST['subject']
        editContact.message = request.POST['message']
        editContact.save()
        return render(request, 'show.html', {'all': Contact.objects.all()})

    return render(request, 'edit.html', {'editContact': editContact})