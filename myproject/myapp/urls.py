from django.contrib import admin
from django.urls import path,include

from myapp import views

urlpatterns = [
  path('',views.index,name='index'),
  path('newsdetail/',views.newsdetail,name='newsdetail'),
  path('dologin/', views.dologin, name='dologin'),
  path('admin_home/', views.admin_home, name='admin_home'),
  path('base/', views.base, name='base'),
  path('doctor_home/', views.doctor_home, name='doctor_home'),
  path('register/', views.register, name='register'),
  path('patient_home/', views.patient_home, name='patient_home'),
  path("dologout/", views.dologout, name="dologout"),
  path("view_doctors/", views.view_doctors, name="view_doctors"),
  path("view_patients/", views.view_patients, name="view_patients"),
  path("delete_patient/<int:id>/", views.delete_patient, name="delete_patient"),
  path("add_medicines/", views.add_medicines, name="add_medicines"),
  path("view_feedback/", views.view_feedback, name="view_feedback"),
  path("approve_doctor/<int:doctor_id>/", views.approve_doctor, name="approve_doctor"),
  path("reject_doctor/<int:doctor_id>/", views.reject_doctor, name="reject_doctor"),
  path("delete_doctor/<int:doctor_id>/", views.delete_doctor, name="delete_doctor"),
  path("medicine_list/", views.medicine_list, name="medicine_list"),
  path("delete_medicine/<int:pk>/", views.delete_medicine, name="delete_medicine"),
  path("submit_feedback", views.submit_feedback, name="submit_feedback"),
  path("reply_feedback/<int:id>/", views.reply_feedback, name="reply_feedback"),
  path("feedback_list", views.feedback_list, name="feedback_list"),
  path("doctor_viewpatients/", views.doctor_viewpatients, name="doctor_viewpatients"),
  path("book_appointment/", views.book_appointment, name="book_appointment"),
  path("doctor_view_appointments/", views.doctor_view_appointments, name="doctor_view_appointments"),
  path('update_status/<int:id>/<str:status>/', views.update_status, name='update_status'),
  path("patient_viewappointments/", views.patient_viewappointments, name="patient_viewappointments"),
  path("patient_view_doctors/", views.patient_view_doctors, name="patient_view_doctors"),
  path("prescribe/<int:appointment_id>/", views.prescribe, name="prescribe"),
  path("doctor_view_prescriptions/", views.doctor_view_prescriptions, name="doctor_view_prescriptions"),
  path('doctor_results/', views.doctor_results, name='doctor_results'),
path('patient_view_prescriptions/', views.patient_view_prescriptions, name='patient_view_prescriptions'),
path('patient_view_results', views.patient_view_results, name='patient_view_results'),

]