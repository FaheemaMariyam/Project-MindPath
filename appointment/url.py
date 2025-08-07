from django.conf.urls import url
from appointment import views

urlpatterns = [
    url('make_appointment/(?P<idd>\w+)',views.make_appointment),
    url('manage_appointment/',views.manage_appointment),
    url('view_appointment/',views.view_appointment),
    url('accept/(?P<idd>\w+)',views.accept),
    url('reject/(?P<idd>\w+)', views.reject),
    url('ap/(?P<idd>\w+)',views.accpt_cooun),
    url('rj/(?P<idd>\w+)', views.rs_counn),
    url('make_appointment_careerguide/(?P<idd>\w+)',views.make_appointment_careerguide),
    url('manage_appointment_careerguide/',views.manage_appointment_careerguide),
    url('view_appointment_careerguide/',views.view_appointment_careerguide),
    url('accept_careerguide/(?P<idd>\w+)',views.accept_careerguide),
    url('reject_careerguide/(?P<idd>\w+)', views.reject_careerguide),
    url('add_slot/(?P<idd>\w+)',views.add_slot),
    url('add_slot_counsellor/(?P<idd>\w+)',views.add_slot_counsellor)

]