from django.conf.urls import url
from awareness import views

urlpatterns = [

url('add_awareness/',views.add_awareness),

url('view_awareness/',views.view_awareness)
]