from django.shortcuts import render
from activity.models import Activity
import datetime
# Create your views here.
from django.http import HttpResponseRedirect
def post_activity(request):
    ss=request.session["u_id"]
    if request.method=='POST':
        obj=Activity()
        obj.activity_name=request.POST.get('un')
        obj.description=request.POST.get('us')
        obj.date=datetime.datetime.today()
        obj.time=datetime.datetime.now()
        obj.counsellor_id=ss
        obj.save()
        return HttpResponseRedirect('/temp/counsellor/')
    return render(request, 'activity/add_activities.html')

def view_activity(request):
    obj = Activity.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'activity/view_activities.html', context)




