from django.shortcuts import render
from suggestion.models import Suggestion
from student.models import Student
from django.http import HttpResponseRedirect
# Create your views here.
def post_suggestion(request):
    ss = request.session["u_id"]
    ob=Student.objects.all()
    context={
        'p':ob
    }
    if request.method == 'POST':
        obj = Suggestion()
        obj.student_id= request.POST.get('st')
        obj.suggestion = request.POST.get('aa')
        obj.careerguide_id= ss
        obj.save()
        return HttpResponseRedirect('/temp/career_guide/')
    return render(request, 'suggestion/suggest_cousellor.html', context)
def view_suggestion(request):

    ss = request.session["u_id"]


    obj = Suggestion.objects.filter(student_id=ss)
    context = {
        'x': obj
    }
    return render(request, 'suggestion/view_suggestion.html',context)