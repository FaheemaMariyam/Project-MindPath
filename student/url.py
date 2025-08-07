from django.conf.urls import url
from student import views

urlpatterns = [
url('register_student/',views.register_student),
url('view_student/',views.view_student),
url('ad_v/',views.ad_vi)
]