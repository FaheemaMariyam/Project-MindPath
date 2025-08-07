from django.conf.urls import url
from job_details import views

urlpatterns = [
url('add_jobdetails/',views.add_job_details),
url('view_jobdetails/',views.view_job_details)


]