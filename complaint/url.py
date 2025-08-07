from django.conf.urls import url
from complaint import views

urlpatterns = [
    url('post_complaint/',views.post_complaint),
    url('view_complaint/', views.view_complaint),
    url('view_replay/',views.view_replay),
    url('post_replay/(?P<idd>\w+)', views.post_replay),
]