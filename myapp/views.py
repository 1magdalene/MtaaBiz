from django.shortcuts import render, redirect, get_object_or_404
from myapp.models import *

# Create your views here.

def error(request):
    return render(request, '404.html')

def details(request):
    return render(request, 'blog-details.html')

def blog(request):
    return render(request, 'blog.html')

def index(request):
    if request.method == 'POST':
        myContact = Contact(
            name = request.POST['name'],
            email = request.POST['email'],
            subject = request.POST['subject'],
            message = request.POST['message']
        )
        myContact.save()
        return redirect('/')
    else:
        return render(request, 'index.html')

def portfolio(request):
    return render(request, 'portfolio-details.html')

def services(request):
    return render(request, 'service-details.html')

def starter(request):
    return render(request, 'starter-page.html') 

def register(request):
    return render(request, 'register.html')

def show(request):
    all = Contact.objects.all()
    return render(request, 'show.html', {'all': all })

def delete(request, id):
    contact = Contact.objects.get(id=id)
    contact.delete()
    return redirect('/show')

def edit(request, id):
    editappointment = get_object_or_404(Contact, id=id)
    if request.method == 'POST':
        editappointment.name = request.POST['name']
        editappointment.email = request.POST['email']
        editappointment.subject = request.POST['subject']
        editappointment.message = request.POST['message']
        editappointment.save()
        return redirect('show')
    else:
        return render(request, 'edit.html', {'contact': editappointment})