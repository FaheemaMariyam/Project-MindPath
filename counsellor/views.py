from django.shortcuts import render
from counsellor.models import Counsellor
from login.models import Login
from django.contrib import messages  # Import messages
from django.core.files.storage import FileSystemStorage
from django.http import HttpResponseRedirect
import smtplib


# Create your views here.

def register_counsellor(request):
    txt=""
    if request.method=='POST':
        obj=Counsellor()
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
        txt="Your registration request has been submitted successfully.You will be notified via email once your request is reviewed and approved.All further updates will also be communicated through email"
    cont={
        'msg':txt
    }
    return render(request, 'counsellor/registercounsellor.html',cont)

def manage_counsellor(request):
    obj = Counsellor.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'counsellor/manage_counsellor.html',context)
def Edit_counsellor(request):
    ss=request.session['u_id']
    obj=Counsellor.objects.get(counsellor_id=ss)
    context={
        'a':obj
    }
    if request.method=="POST":
        obj = Counsellor.objects.get(counsellor_id=ss)
        obj.name=request.POST.get('cd')
        obj.qualification= request.POST.get('ps')
        obj.place= request.POST.get('cs')
        obj.gender= request.POST.get('gen')
        obj.age= request.POST.get('cr')
        obj.email= request.POST.get('ch')
        obj.phone= request.POST.get('cm')
        obj.username= request.POST.get('co')
        obj.password= request.POST.get('cm')
        obj.experience= request.POST.get('cr')
        obj.save()
        txt = "Your profile has been updated successfully.Any further updates will be communicated via email"
        context = {
            'msg': txt
        }

        return HttpResponseRedirect('/temp/counsellor/editcounsellor.html')
    return render(request, 'counsellor/editcounsellor.html',context)


def update_counsellor(request,idd):
    obj=Counsellor.objects.get(counsellor_id=idd)
    context={
        'a':obj
    }
    if request.method=="POST":
        obj = Counsellor.objects.get(counsellor_id=idd)
        obj.name=request.POST.get('cd')
        obj.qualification= request.POST.get('ps')
        obj.place= request.POST.get('cs')
        obj.gender= request.POST.get('gen')
        obj.age= request.POST.get('cr')
        obj.email= request.POST.get('ch')
        obj.phone= request.POST.get('cm')
        # obj.username= request.POST.get('co')
        # obj.password= request.POST.get('cm')
        obj.experience= request.POST.get('cr')
        obj.save()
        txt = "Counsellor profile has been updated successfully."
        context = {
            'msg': txt
        }
    return render(request, 'counsellor/updatecounsellor.html',context)

def delete(request,idd):
    obj=Counsellor.objects.get(counsellor_id=idd)
    obj.delete()
    return manage_counsellor(request)


def manage_byadmin(request):
    obj = Counsellor.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'counsellor/manage.html',context)


def view_car(request):
    obj = Counsellor.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'counsellor/carrer.html',context)

def approve(request,idd):
    obj=Counsellor.objects.get(counsellor_id=idd)
    obj.status="approved"
    obj.save()

    ob = Login()
    ob.username = obj.username
    ob.password = obj.password
    ob.u_id = obj.counsellor_id
    ob.type = "counsellor"
    ob.save()

    email = "projectmailbg@gmail.com"
    em=obj.email

    sub = "Counsellor Registration Request"
    # msg = 'Username:' + em + '& Password: ' + 'pwd
    msg='dear'+obj.username+'Welcome to MindPath Your request for counsellor registration has been approved.You can now login using your username and password.All further updates will be sent to your registered email,so please check your inbox regularly.Thankyou for joining us.The MindPath Team.'
    text = f'subject :{sub}\n\n{msg}'
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(email, 'iqjjrhsyerovorav')
    server.sendmail(email, str(em), text)


    return manage_byadmin(request)

def reject(request,idd):
    obj=Counsellor.objects.get(counsellor_id=idd)
    obj.status="rejected"
    obj.save()
    email = "projectmailbg@gmail.com"
    em = obj.email
    sub="Counsellor Registration Request"
    msg='dear'+obj.username+'your request for the counsellor registration is regected because your ome certificates are not clear .So please reupload your certificatesto accept your registration'
    text = f'subject :{sub}\n\n{msg}'
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(email, 'iqjjrhsyerovorav')
    server.sendmail(email, str(em), text)
    return manage_byadmin(request)

def view_counsellor(request):
    obj = Counsellor.objects.all()
    context = {
        'x': obj
    }

    return render(request, 'counsellor/view_counsellor.html',context)



