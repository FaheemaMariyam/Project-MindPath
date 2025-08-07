"""mindpath URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf.urls import url,include
from temp import views
# from temp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    url('activity/', include('activity.url')),
    url('appointment/',include('appointment.url')),
    url('awareness/',include('awareness.url')),
    url('career_workshop/', include('career_workshop.url')),
    url('careerguide/', include('careerguide.url')),
    url('complaint/', include('complaint.url')),
    url('counsellor/', include('counsellor.url')),
    url('job_details/', include('job_details.url')),
    url('login/', include('login.url')),
    url('programs/', include('programs.url')),
    url('review/', include('review.url')),
    url('schedule/', include('schedule.url')),
    url('student/', include('student.url')),
    url('suggestion/', include('suggestion.url')),
    url('temp/', include('temp.url')),
    url('chat/',include('chat.url')),
    url('chat2/',include('chat2.url')),
    url('predict/',include('predict.url')),
    url('$', views.home)
     ]