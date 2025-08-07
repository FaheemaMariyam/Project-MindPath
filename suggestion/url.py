from django.conf.urls import url
from suggestion import views

urlpatterns = [
url('post_suggestion/',views.post_suggestion),
url('view_suggestion/',views.view_suggestion)
]