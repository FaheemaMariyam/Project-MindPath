from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'temp/home.html')

def admin(request):
    return render(request, 'temp/admin.html')

def career_guide(request):
    return render(request, 'temp/career_guide.html')

def student(request):
    return render(request, 'temp/student.html')

def counsellor(request):
    return render(request, 'temp/counsellor.html')

def about(request):
    return render(request, 'temp/about.html')

def test(request):
    return render(request, 'temp/test.html')