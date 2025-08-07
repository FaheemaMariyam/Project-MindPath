from django.shortcuts import render
from awareness.models import  Awareness
from django.http import HttpResponseRedirect
# Create your views here.
def add_awareness(request):
    ss = request.session["u_id"]
    if request.method=='POST':
        obj=Awareness()
        obj.awareness_name=request.POST.get('aa')
        obj.description=request.POST.get('ag')
        obj.counsellor_id=ss
        obj.save()
        return HttpResponseRedirect('/temp/counsellor/')
    return render(request, 'awareness/add_awareness.html')
def view_awareness(request):
    obj = Awareness.objects.all()
    context = {
        'x': obj
    }

    return render(request, 'awareness/view_awareness.html',context)
