from django.conf.urls import url
from schedule import views

urlpatterns = [
url('add_schedule/',views.add_schedule),
url('view_schedule/',views.view_schedule),
url('add_schedule_careerguide/',views.add_schedule_careerguide),
url('view_schedule_careerguide/',views.view_schedule_careerguide)
]