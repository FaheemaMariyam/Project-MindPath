from django.shortcuts import render
from student.models import Student
from chat2.models import Chat2
import datetime
from django.db.models import Q
from counsellor.models import Counsellor
# Create your views here.
from login.models import Login


def con(request):
    ob= Counsellor.objects.all()
    context={
        'u':ob
    }
    return render(request,'chat2/viewcon.html',context)

def cochat(request,idd):
    ss=request.session["u_id"]
    obj = Counsellor.objects.get(counsellor_id=idd)
    ob = Chat2.objects.filter(Q(student_id=ss) & Q(counsellor_id=idd))
    context = {
        'kk': ob,
        'uu': obj,
    }
    if request.method == 'POST':
        obk = Chat2()
        obk.message = request.POST.get('mssg')
        obk.counsellor_id=idd
        obk.student_id=ss
        obk.rectype="counsellor"
        obk.sendertype = "student"
        obk.save()
    return render(request, 'chat2/chatuser1.html',context)



def std(request):
    ob=Student.objects.all()
    context={
        'u':ob
    }
    return render(request,'chat2/view user.html',context)


def stchat(request,idd):
    ss = request.session["u_id"]
    obj =Student.objects.get(student_id=idd)
    ob=Chat2.objects.filter(Q(student_id=idd) & Q(counsellor_id=ss))
    context={
        'kk':ob,
        'uu':obj,
    }

    if request.method=='POST':
        obk=Chat2()
        obk.message=request.POST.get('mssg')
        obk.student_id=idd
        obk.counsellor_id=ss
        obk.rectype="student"
        obk.sendertype="counsellor"
        obk.save()
    return render(request, 'chat2/chatuser2.html',context)
