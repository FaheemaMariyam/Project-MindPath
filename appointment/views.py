from django.shortcuts import render
from appointment.models import Appointment
from schedule.models import Schedule
from datetime import datetime
from careerguide.models import Careerguide
from counsellor.models import Counsellor
from django.http import HttpResponseRedirect
import smtplib
# Create your views here.
def make_appointment(request,idd):
    ss = request.session["u_id"]
    # ob=Counsellor.objects.get(counsellor_id=idd1)
    obc=Schedule.objects.get(schedule_id=idd)
    context={
        # 'x':ob,
        'yr':obc
    }

    if request.method=='POST':
        obj=Appointment()
        obj.student_id=ss
        obj.counsellor_id=idd
        obj.date=request.POST.get('ab')
        obj.time=request.POST.get('ac')
        obj.schedule_id=idd
        obj.status='pending'
        obj.type='counselor'
        obj.save()
        txt = "Your appointment has been booked successfully.You can check your appointment details in the Appointment Status section.We will also notify you via email,so do not forget to check your inbox for updates"
        context = {
            'msg': txt
        }
    return render(request, 'appointment/makeappointment.html',context)
# def make_appointment_careerguide(request, idd):
#     ss = request.session["u_id"]
#     # ob=Careerguide.objects.get(careerguide_id=idd)
#     objc=Schedule.objects.get(schedule_id=idd)
#     context={
#         # 'x':ob,
#         'yt':objc
#     }
#     if request.method=='POST':
#         obj=Appointment()
#         obj.student_id=ss
#         obj.counsellor_id=1
#         obj.date=request.POST.get('ab')
#         obj.time=request.POST.get('ac')
#         obj.schedule_id=idd
#         obj.type='career'
#         obj.status='pending'
#         obj.save()
#         txt = "Your appointment has been booked successfully.You can check your appointment details in the Appointment Status section.We will also notify you via email,so don't forget to check your inbox for updates"
#         context = {
#             'msg': txt
#         }
#     return render(request, 'appointment/makeappointment_careerguide.html',context)
def make_appointment_careerguide(request, idd):
    ss = request.session["u_id"]
    objc = Schedule.objects.get(schedule_id=idd)
    context = {
        'yt': objc
    }

    if request.method == 'POST':
        obj = Appointment()
        obj.student_id = ss
        obj.counsellor_id = 1

        # Convert the date format to YYYY-MM-DD
        input_date = request.POST.get('ab')
        formatted_date = datetime.strptime(input_date, "%B %d, %Y").strftime("%Y-%m-%d")
        obj.date = formatted_date

        obj.time = request.POST.get('ac')
        obj.schedule_id = idd
        obj.type = 'career'
        obj.status = 'pending'
        obj.save()

        txt = "Your appointment has been booked successfully. You can check your appointment details in the Appointment Status section. We will also notify you via email, so do not forget to check your inbox for updates."
        context = {'msg': txt}

    return render(request, 'appointment/makeappointment_careerguide.html', context)


def manage_appointment(request):
    ss = request.session["u_id"]
    obj = Appointment.objects.filter(Q(schedule__counsellor_id=ss) & (Q(type='counselor')))
    context = {
        'x': obj
    }
    return render(request, 'appointment/manage_appointment.html',context)


def accpt_cooun(request,idd):
    obj=Appointment.objects.get(appointment_id=idd)
    obj.status="accepted"
    obj.save()
    return manage_appointment(request)


def rs_counn(request,idd):
    obj=Appointment.objects.get(appointment_id=idd)
    obj.status="rejected"
    obj.save()
    return manage_appointment(request)

from django.db.models import Q


def manage_appointment_careerguide(request):
    ss = request.session["u_id"]
    obj = Appointment.objects.filter(Q(schedule__careerguide_id=ss) & (Q(type='career')))
    context = {
        'x': obj
    }
    return render(request, 'appointment/manage_appointment_careerguide.html',context)
def view_appointment(request):
    ss = request.session["u_id"]
    obj = Appointment.objects.filter(Q(student_id=ss) & (Q(type='counselor')))
    context = {
        'x': obj
    }
    return render(request, 'appointment/view_appointmentstatus.html',context)

from django.db.models import Q

def view_appointment_careerguide(request):
    ss = request.session["u_id"]
    obj = Appointment.objects.filter(Q(student_id=ss) & (Q(type='career')))
    context = {
        'x': obj
    }

    return render(request, 'appointment/view_appointmentstatus_careerguide.html',context)
def accept(request,idd):
    obj=Appointment.objects.get(appointment_id=idd)
    obj.status="accepted"
    obj.save()

    return manage_appointment_careerguide(request)
def accept_careerguide(request,idd):
    obj=Appointment.objects.get(appointment_id=idd)
    obj.status="accepted"
    obj.save()
    return manage_appointment_careerguide(request)


def reject(request,idd):
    obj=Appointment.objects.get(appointment_id=idd)
    obj.status="rejected"
    obj.save()
    return manage_appointment_careerguide(request)
def reject_careerguide(request,idd):
    obj=Appointment.objects.get(appointment_id=idd)
    obj.status="rejected"
    obj.save()
    return manage_appointment_careerguide(request)



def add_slot(request,idd):
    if request.method == 'POST':
        obj=Appointment.objects.get(appointment_id=idd)
        obj.slot=request.POST.get('slot')
        obj.save()

        return HttpResponseRedirect('/temp/career_guide/')
    return render(request,'appointment/slot.html')

def add_slot_counsellor(request,idd):
    if request.method == 'POST':
        obj=Appointment.objects.get(appointment_id=idd)
        obj.slot=request.POST.get('slot')
        obj.save()
        return HttpResponseRedirect('/temp/counsellor/')

    return render(request,'appointment/slot_counsellor.html')


