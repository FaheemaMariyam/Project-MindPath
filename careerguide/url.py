# from django.conf.urls import url
# from careerguide import views
#
# urlpatterns = [
#     url('register_careerguide/', views.register_careerguide),
#     url('manage_careerguide/', views.manage_careerguide),
#     url('approve/(?P<idd>\w+)', views.approve),
#     url('reject/(?P<idd>\w+)', views.reject),
#     url('adminmanage/', views.adminmanage),
#     url('delete/(?P<idd>\w+)', views.delete),
#     url('updateself/', views.update_self),
#     url('edit/(?P<idd>\w+)', views.edit),
#
#     url('view_careerguide/',views.view_careerguide),
#     url('viewcounsellor_careerguide/',views.viewcounsellor_careerguide),
#     # url('update/(?P<idd>\w+)',views.update_careerguide),
#
#
# ]
from django.urls import path
from careerguide import views

urlpatterns = [
    path('register_careerguide/', views.register_careerguide),
    path('manage_careerguide/', views.manage_careerguide),
    path('approve/<int:idd>/', views.approve),
    path('reject/<int:idd>/', views.reject),
    path('adminmanage/', views.adminmanage),
    path('delete/<int:idd>/', views.delete),
    path('updateself/', views.update_self),
    path('edit/<int:idd>/', views.edit),
    path('view_careerguide/', views.view_careerguide),
    path('viewcounsellor_careerguide/', views.viewcounsellor_careerguide),
]
