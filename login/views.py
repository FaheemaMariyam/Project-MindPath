from django.shortcuts import render
from django.http import HttpResponseRedirect
from login.models import Login
# Create your views here.
def login(request):
    if request.method=='POST':
        username=request.POST.get('un')
        password=request.POST.get('ps')
        obj=Login.objects.filter(username=username,password=password)
        print(len(obj))
        tp=""
        for ob in obj:
            tp=ob.type
            uid=ob.u_id
            if tp=="admin":
                request.session["u_id"]=uid
                return HttpResponseRedirect('/temp/admin/')
            elif tp=="careerguide":
                request.session["u_id"]=uid
                return HttpResponseRedirect('/temp/career_guide/')
            elif tp == "counsellor":
                request.session["u_id"] = uid
                return HttpResponseRedirect('/temp/counsellor/')
            elif tp == "student":
                request.session["u_id"] = uid
                return HttpResponseRedirect('/temp/student/')
        else:
            objlist="username or password incorrect...please try again..."
            context={
                'msg':objlist
            }
            return render(request, 'login/login.html',context)
    return render(request, 'login/login.html')
