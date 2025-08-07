from django.shortcuts import render
from review.models import Review
from django.http import HttpResponseRedirect
import datetime
# Create your views here.
def post_review(request):
    ss = request.session["u_id"]
    if request.method=='POST':
        obj=Review()
        obj.review=request.POST.get('aa')
        obj.date = datetime.datetime.today()
        obj.time = datetime.datetime.now()
        obj.student_id=ss
        obj.save()
        return HttpResponseRedirect('/temp/student/')
    return render(request, 'review/post_review.html')
def viewcareerguide_review(request):
    obj = Review.objects.all()
    context = {
        'x': obj
    }

    return render(request, 'review/view_review(career_guide).html',context)
def viewcounsellor_review(request):
    obj = Review.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'review/view_review(counsellor).html',context)
def view_review(request):
    obj =Review.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'review/view_review.html',context)