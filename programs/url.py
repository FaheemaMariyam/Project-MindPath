from django.conf.urls import url
from programs import views

urlpatterns = [
url('conduct_program/',views.conduct_programs),
url('view_program/',views.view_programs)
]