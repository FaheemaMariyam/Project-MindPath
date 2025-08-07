from django.shortcuts import render
from complaint.models import Complaint
from django.http import HttpResponseRedirect
import datetime
# Create your views here.
def post_complaint(request):
    ss = request.session["u_id"]
    if request.method=='POST':
        obj=Complaint()
        obj.complaint=request.POST.get('aa')
        obj.reply='pending'
        obj.date=datetime.datetime.today()
        obj.time=datetime.datetime.now()
        obj.student_id=ss
        obj.save()
        return HttpResponseRedirect('/temp/student/')
    return render(request, 'complaint/post_complaint.html')
def view_complaint(request):
    obj = Complaint.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'complaint/view_complaint.html',context)
def view_replay(request):
    ss = request.session["u_id"]
    obj = Complaint.objects.filter(student_id=ss)
    context = {
        'x': obj
    }
    return render(request, 'complaint/view_replay.html',context)
def post_replay(request,idd):
    if request.method=='POST':
        obj=Complaint.objects.get(complaint_id=idd)
        obj.reply=request.POST.get('ab')
        obj.save()
        return view_complaint(request)

    return render(request, 'complaint/post_replay.html')
