from django.conf.urls import url
from activity import views

urlpatterns=[
    url('post_activity/',views.post_activity),
    url('view_activity/',views.view_activity)

]