from django.shortcuts import render
from career_workshop.models import CareerWorkshop
from django.http import HttpResponseRedirect
# Create your views here.
def add_career_workshop(request):
    ss = request.session["u_id"]
    if request.method=='POST':
        obj=CareerWorkshop()
        obj.careeer_workshop_name=request.POST.get('un')
        obj.description=request.POST.get('us')
        obj.careerguide_id=ss
        obj.date=request.POST.get('uk')
        obj.time=request.POST.get('up')
        obj.phone=request.POST.get('uv')
        obj.email=request.POST.get('uo')
        obj.link = request.POST.get('xv')
        obj.save()
        return HttpResponseRedirect('/temp/career_guide/')
    return render(request, 'career_workshop/addcareerworkshops.html')
def view_career_workshop(request):
    obj = CareerWorkshop.objects.all()
    context = {
        'x': obj
    }

    return render(request, 'career_workshop/viewcareerworkshops.html',context)
