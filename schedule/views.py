from django.shortcuts import render
from schedule.models import Schedule
# Create your views here.
from django.http import HttpResponseRedirect
def add_schedule(request):
    ss=request.session["u_id"]
    if request.method=='POST':
        obj=Schedule()
        obj.date = request.POST.get('aa')
        obj.time = request.POST.get('ac')
        obj.phone = request.POST.get('ad')
        obj.counsellor_id=ss
        obj.type='counsellor'
        obj.save()
        return HttpResponseRedirect('/temp/counsellor/')
    return render(request, 'schedule/add_schedule.html')
def add_schedule_careerguide(request):
    ss=request.session["u_id"]
    if request.method=='POST':
        obj=Schedule()
        obj.date = request.POST.get('aa')
        obj.time = request.POST.get('ac')
        obj.phone = request.POST.get('ad')
        obj.type='careerguide'
        obj.careerguide_id=ss
        obj.save()
        return HttpResponseRedirect('/temp/career_guide/')
    return render(request, 'schedule/add_schedule_careerguide.html')
def view_schedule(request):
    obj =Schedule.objects.filter(type='counsellor')
    context = {
        'x': obj
    }
    return render(request, 'schedule/view_schedule.html',context)
def view_schedule_careerguide(request):
    obj =Schedule.objects.filter(type='careerguide')
    context = {
        'x': obj
    }
    return render(request, 'schedule/view_schedule_careerguide.html',context)