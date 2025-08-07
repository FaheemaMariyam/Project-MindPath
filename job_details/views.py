from django.shortcuts import render
from job_details.models import JobDetails
from django.http import HttpResponseRedirect
# Create your views here.
def add_job_details(request):
    sf = request.session["u_id"]
    if request.method == 'POST':
        obj = JobDetails()
        obj.job_name = request.POST.get('un')
        obj.description= request.POST.get('us')
        obj.department= request.POST.get('uk')
        obj.place= request.POST.get('up')
        obj.salary= request.POST.get('um')
        obj.qualification= request.POST.get('uj')
        obj.phone = request.POST.get('uv')
        obj.email= request.POST.get('uo')
        obj.careerguide_id=sf

        obj.save()
        return HttpResponseRedirect('/temp/career_guide/')
    return render(request, 'job_details/addjobdetails.html')
def view_job_details(request):
    obj = JobDetails.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'job_details/viewjobdetails.html',context)