from django.shortcuts import render
from programs.models import Programs
from django.http import HttpResponseRedirect
from datetime import datetime
# Create your views here.

def conduct_programs(request):
    ss = request.session["u_id"]
    if request.method == 'POST':
        obj = Programs()
        obj.program_name = request.POST.get('un')
        obj.description = request.POST.get('us')
        obj.date = request.POST.get('uk')
        obj.time = request.POST.get('up')
        obj.phone = request.POST.get('uv')
        obj.email = request.POST.get('uo')
        obj.link = request.POST.get('ur')
        obj.careerguide_id = ss


        obj.save()
        return HttpResponseRedirect('/temp/career_guide/')
    return render(request, 'programs/conductprogram.html')


def view_programs(request):
    obj = Programs.objects.all()
    # c=datetime.today()
    # for i in obj:
    #     if c<i.date:
    #         dat_ne=i.date
    #         print(dat_ne)



    # print(c)


    context = {
        'x': obj

    }
    return render(request, 'programs/view_program.html',context)
