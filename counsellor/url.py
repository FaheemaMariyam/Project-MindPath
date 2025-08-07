from django.conf.urls import url
from counsellor import views

urlpatterns = [
    url('register_counsellor/',views.register_counsellor),
    url('manage_counsellor/', views.manage_counsellor),
    url('update_counsellor/(?P<idd>\w+)',views.update_counsellor),
    url('Edit_counsellor/', views.Edit_counsellor),
    url('delete/(?P<idd>\w+)', views.delete),
    url('manage_byadmin/', views.manage_byadmin),
    url('approve/(?P<idd>\w+)', views.approve),
    url('reject/(?P<idd>\w+)', views.reject),
    url('view_counsellor/',views.view_counsellor),
    url('car_vi/', views.view_car),
    # url('update/(?P<idd>\w+)',views.update_counsellor),


]
# from django.urls import path
# from counsellor import views
#
# urlpatterns = [
#     path('register_counsellor/', views.register_counsellor),
#     path('manage_counsellor/', views.manage_counsellor),
#     path('update_counsellor/<int:idd>/', views.update_counsellor),
#     path('Edit_counsellor/<int:idd>/', views.Edit_counsellor),
#     path('delete/<int:idd>/', views.delete),
#     path('manage_byadmin/', views.manage_byadmin),
#     path('approve/<int:idd>/', views.approve),
#     path('reject/<int:idd>/', views.reject),
#     path('view_counsellor/', views.view_counsellor),
# ]