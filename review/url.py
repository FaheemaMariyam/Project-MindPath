from django.conf.urls import url
from review import views

urlpatterns = [
url('post_review/',views.post_review),
url('viewcareerguide_review/',views.viewcareerguide_review),
url('viewcounsellor_review/',views.viewcounsellor_review),
url('view_review/',views.view_review)

]