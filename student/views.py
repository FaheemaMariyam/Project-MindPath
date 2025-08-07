from django.shortcuts import render
from student.models import Student
from login.models import Login
from django.contrib import messages
import smtplib
# Create your views here.
# def register_student(request):
#     txt=""
#     if request.method == 'POST':
#         obj = Student()
#         obj.student_name = request.POST.get('aa')
#         obj.date_of_birth = request.POST.get('ab')
#         obj.phone = request.POST.get('ac')
#         obj.email = request.POST.get('ad')
#         obj.address = request.POST.get('ae')
#         obj.place = request.POST.get('af')
#         obj.pin= request.POST.get('ag')
#         obj.gender = request.POST.get('gen')
#         obj.enrollment_date = request.POST.get('ai')
#         obj.qualification = request.POST.get('aj')
#         obj.username = request.POST.get('co')
#         obj.password = request.POST.get('cx')
#         obj.save()
#
#         ob = Login()
#         ob.username = obj.username
#         ob.password = obj.password
#         ob.u_id = obj.student_id
#         ob.type = "student"
#         ob.save()
#         txt = "Your registration  has been successfully completed.You will receive further updates and important information via email"
#     cont={
#         'msg':txt
#         }
#
#     return render(request, 'student/register(student).html', cont)


from django.core.exceptions import ValidationError

def register_student(request):
    txt = ""
    if request.method == 'POST':
        # Check if the username already exists in either Student or Login table
        username = request.POST.get('co')
        if Student.objects.filter(username=username).exists() or Login.objects.filter(username=username).exists():
            txt = "This username is already taken. Please choose another one."
        else:
            # If the username is unique, proceed with registration
            obj = Student()
            obj.student_name = request.POST.get('aa')
            obj.date_of_birth = request.POST.get('ab')
            obj.phone = request.POST.get('ac')
            obj.email = request.POST.get('ad')
            obj.address = request.POST.get('ae')
            obj.place = request.POST.get('af')
            obj.pin = request.POST.get('ag')
            obj.gender = request.POST.get('gen')
            obj.enrollment_date = request.POST.get('ai')
            obj.qualification = request.POST.get('aj')
            obj.username = username
            obj.password = request.POST.get('cx')
            obj.save()

            # Creating login record
            ob = Login()
            ob.username = obj.username
            ob.password = obj.password
            ob.u_id = obj.student_id
            ob.type = "student"
            ob.save()
            email = "projectmailbg@gmail.com"
            em = obj.email
            sub = "Student Registration"
            # msg = 'Username:' + em + '& Password: ' + 'pwd
            msg = 'dear' + obj.username + 'Welcome to MindPath! Thank you for your registration.Now you can log in using your username and password.All further updates will be sent to your email,so do not forget to check your inbox'
            text = f'subject :{sub}\n\n{msg}'
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(email, 'iqjjrhsyerovorav')
            server.sendmail(email, str(em), text)

            # Registration success message
            txt = "Your registration has been successfully completed. You will receive further updates and important information via email."

    # Context for template rendering
    cont = {
        'msg': txt
    }

    return render(request, 'student/register(student).html', cont)

def view_student(request):
    obj = Student.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'student/view_student.html',context)



def ad_vi(request):
    obj = Student.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'student/view_stud_ad.html',context)