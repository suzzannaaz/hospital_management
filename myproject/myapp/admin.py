from django.contrib import admin
from .models import *
from django.contrib.auth.admin import UserAdmin


admin.site.register(CustomUser)
admin.site.register(Doctor)
admin.site.register(Patient)
admin.site.register(Medicine)
admin.site.register(Feedback)
admin.site.register(Appointment)
admin.site.register(Prescription)
admin.site.register(Result)







