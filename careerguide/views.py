from django.shortcuts import render
from careerguide.models import Careerguide
from login.models import Login
from django.http import HttpResponseRedirect
from django.core.files.storage import FileSystemStorage
import smtplib
from django.contrib import messages  # Import messages
# Create your views here.

def register_careerguide(request):
    txt=""
    if request.method=='POST':
        obj=Careerguide()
        obj.name=request.POST.get('cd')
        obj.qualification= request.POST.get('ps')
        obj.place= request.POST.get('cs')
        obj.gender= request.POST.get('gen')
        obj.age= request.POST.get('cr')
        obj.email= request.POST.get('ch')
        obj.phone= request.POST.get('cm')
        obj.username= request.POST.get('co')
        obj.password= request.POST.get('cx')
        obj.experience= request.POST.get('cz')
        myfile=request.FILES['im']
        fs=FileSystemStorage()
        filename=fs.save(myfile.name,myfile)
        obj.certificate=myfile.name
        obj.status="pending"
        obj.save()
        txt = "Your registration request has been submitted successfully.You will be notified via email once your request is reviewed and approved.All further updates will also be communicated through email"
    cont = {
            'msg': txt
        }
    return render(request, 'careerguide/registercareerguide.html', cont)
    # return render(request, 'careerguide/registercareerguide.html')

def manage_careerguide(request):
    obj = Careerguide.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'careerguide/view_careerguide(admin).html', context)

def approve(request,idd):
    obj=Careerguide.objects.get(careerguide_id=idd)
    obj.status="approved"
    obj.save()

    ob=Login()
    ob.username=obj.username
    ob.password=obj.password
    ob.u_id=obj.careerguide_id
    ob.type="careerguide"
    ob.save()
    email = "projectmailbg@gmail.com"
    em = obj.email

    sub = "Careerguide Registration Request"
    # msg = 'Username:' + em + '& Password: ' + 'pwd
    msg = 'dear' + obj.username + 'your request for the careerguide registration is accepted.Now you can login with your username and password.further updations are inform you through the gmail'
    text = f'subject :{sub}\n\n{msg}'
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(email, 'iqjjrhsyerovorav')
    server.sendmail(email, str(em), text)
    return manage_careerguide(request)

def reject(request,idd):
    obj = Careerguide.objects.get(careerguide_id=idd)
    obj.status = "rejected"
    obj.save()
    email = "projectmailbg@gmail.com"
    em = obj.email
    sub = "Careerguide Registration Request"
    msg = 'dear' + obj.username + 'your request for the careerguide registration is regected because your some certificates are not clear .So please reupload your certificatesto accept your registration'
    text = f'subject :{sub}\n\n{msg}'
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(email, 'iqjjrhsyerovorav')
    server.sendmail(email, str(em), text)
    return manage_careerguide(request)



def adminmanage(request):
    obj=Careerguide.objects.all()
    context={
        'a':obj
    }
    return render(request, 'careerguide/manage_careerguide.html',context)

def delete(request,idd):
    obj=Careerguide.objects.get(careerguide_id=idd)
    obj.delete()
    return adminmanage(request)
def edit(request,idd):
    obj=Careerguide.objects.get(careerguide_id=idd)
    context={
        'a':obj
    }
    if request.method=='POST':
        obj=Careerguide.objects.get(careerguide_id=idd)
        obj.name=request.POST.get('cd')
        obj.qualification= request.POST.get('ps')
        obj.place= request.POST.get('cs')
        obj.gender= request.POST.get('gen')
        obj.age= request.POST.get('cr')
        obj.email= request.POST.get('ch')
        obj.phone= request.POST.get('cm')
        # obj.username= request.POST.get('co')
        # obj.password= request.POST.get('cx')
        obj.experience= request.POST.get('cz')
        obj.save()
        txt = "Careerguide profile has been updated successfully."
        context = {
            'msg': txt
        }
        # return adminmanage(request)

    return render(request, 'careerguide/edit.html', context)



def update_self(request):
    ss=request.session['u_id']
    obj=Careerguide.objects.get(careerguide_id=ss)
    context={
        'a':obj
    }
    if request.method=='POST':
        obj=Careerguide.objects.get(careerguide_id=ss)
        obj.name=request.POST.get('cd')
        obj.qualification= request.POST.get('ps')
        obj.place= request.POST.get('cs')
        obj.gender= request.POST.get('gen')
        obj.age= request.POST.get('cr')
        obj.email= request.POST.get('ch')
        obj.phone= request.POST.get('cm')
        obj.username= request.POST.get('co')
        obj.password= request.POST.get('cx')
        obj.experience= request.POST.get('cz')
        obj.save()

        txt = "Your profile has been updated successfully.Any further updates will be communicated via email"
        context = {
            'msg': txt
        }
        # return HttpResponseRedirect('/temp/career_guide/')
    return render(request, 'careerguide/updateselfe.html',context)
def view_careerguide(request):
    obj = Careerguide.objects.all()
    context = {
        'x': obj
    }

    return render(request, 'careerguide/view_careerguide.html',context)
def viewcounsellor_careerguide(request):
    obj = Careerguide.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'careerguide/view_counsellor(career_guide).html',context)

