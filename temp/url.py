from django.conf.urls import url
from temp import views

urlpatterns=[
    url('home/',views.home),
    url('admin/',views.admin),
    url('career_guide/',views.career_guide),
    url('student/',views.student),
    url('counsellor/',views.counsellor),
    url('about/', views.about),
    url('test/', views.test)

]
