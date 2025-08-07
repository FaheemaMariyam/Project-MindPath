from django.conf.urls import url
from career_workshop import views

urlpatterns = [
url('add_careerworkshop/',views.add_career_workshop),
url('view_careerworkshop/',views.view_career_workshop)

]