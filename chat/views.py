from django.shortcuts import render
from student.models import Student
from chat.models import Chat
import datetime
from django.db.models import Q
from careerguide.models import Careerguide
# Create your views here.
from login.models import Login


def con(request):
    ob= Careerguide.objects.all()
    context={
        'u':ob
    }
    return render(request,'chat/viewcon.html',context)

def cochat(request,idd):
    ss=request.session["u_id"]
    obj = Careerguide.objects.get(careerguide_id=idd)
    ob = Chat.objects.filter(Q(student_id=ss) & Q(careerguide_id=idd))
    context = {
        'kk': ob,
        'uu': obj,
    }
    if request.method == 'POST':
        obk = Chat()
        obk.message = request.POST.get('mssg')
        obk.careerguide_id=idd
        obk.student_id=ss
        obk.rectype="careerguide"
        obk.sendertype = "student"
        obk.save()
    return render(request, 'chat/chatuser1.html',context)



def std(request):
    ob=Student.objects.all()
    context={
        'u':ob
    }
    return render(request,'chat/view user.html',context)


def stchat(request,idd):
    ss = request.session["u_id"]
    obj =Student.objects.get(student_id=idd)
    ob=Chat.objects.filter(Q(student_id=idd) & Q(careerguide_id=ss))
    context={
        'kk':ob,
        'uu':obj,
    }

    if request.method=='POST':
        obk=Chat()
        obk.message=request.POST.get('mssg')
        obk.student_id=idd
        obk.careerguide_id=ss
        obk.rectype="student"
        obk.sendertype="careerguide"
        obk.save()
    return render(request, 'chat/chatuser2.html',context)
