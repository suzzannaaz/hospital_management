from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth import authenticate, login,logout
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from .models import CustomUser,Doctor,Patient,Medicine,Feedback,Appointment,Prescription,Result
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from django.utils.decorators import method_decorator
# Create your views here.

def index(request):
   return render(request,'index.html')
def base(request):
   return render(request,'base.html')
def admin_home(request):
   return render(request,'admin_home.html')
def doctor_home(request):
   return render(request,'doctor_home.html')
def patient_home(request):
   return render(request,'patient_home.html')
def newsdetail(request):
   return render(request,'news-detail.html')
def dologout(request):
    logout(request)
    return redirect('dologin')
def dologin(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(request, username=email, password=password)

        if user is not None:
            login(request, user)
            user_type = int(user.user_type)

            if user_type == 1:
                return redirect('admin_home')       # change name
            elif user_type == 2:
                return redirect('doctor_home')      # change name
            elif user_type == 3:
                return redirect('patient_home')     # change name
            else:
                return redirect('dologin')
        else:
            messages.error(request, 'Invalid Email or Password')
            return redirect('dologin')

    return render(request, 'login.html')


def register(request):
    if request.method == "POST":
        first = request.POST.get("first_name")
        last = request.POST.get("last_name")
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        user_type = request.POST.get("user_type")

        specialization = request.POST.get("specialization")
        phone = request.POST.get("phone")

        # ✅ Added for Patient
        gender = request.POST.get("gender")
        address = request.POST.get("address")

        profile_pic = request.FILES.get("profile_pic")

        # ✅ Create User
        user = CustomUser(
            first_name=first,
            last_name=last,
            username=username,
            email=email,
            user_type=user_type,
            profile_pic=profile_pic
        )
        user.password = make_password(password)
        user.save()

        # ✅ Doctor
        if user_type == "2":
            Doctor.objects.create(
                admin=user,
                specialization=specialization,
                phone=phone
            )

        # ✅ Patient
        elif user_type == "3":
            Patient.objects.create(
                admin=user,
                gender=gender,
                address=address
            )

        return redirect("dologin")

    return render(request, "register.html")



def view_doctors(request):
    doctors = Doctor.objects.all()
    return render(request, "viewdoctors.html", {"doctors": doctors})

def view_patients(request):
    patients = Patient.objects.all()
    return render(request, "viewpatients.html", {"patients": patients})

def delete_patient(request, id):
    patient = Patient.objects.get(id=id)
    user = patient.admin
    patient.delete()
    user.delete()     # Remove linked user also
    return redirect("view_patients")

def add_medicines(request):
    if request.method == "POST":
        name = request.POST.get('name')
        description = request.POST.get('description')
        stock = request.POST.get('stock')
        price = request.POST.get('price')

        Medicine.objects.create(
            name=name,
            description=description,
            stock=stock,
            price=price
        )

        return redirect("medicine_list")   # modify if needed

    return render(request, "add_medicines.html")

def view_feedback(request):
    feedbacks = Feedback.objects.all().order_by("-created_at")
    return render(request, "view_feedback.html", {"feedbacks": feedbacks})

def approve_doctor(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    doctor.status = True
    doctor.save()
    return redirect("view_doctors")

def reject_doctor(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    doctor.status = False
    doctor.save()
    return redirect("view_doctors")


def delete_doctor(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    doctor.admin.delete()   # deleting user deletes doctor
    return redirect("view_doctors")

def medicine_list(request):
    medicines = Medicine.objects.all()
    return render(request, "medicine_list.html", {"medicines": medicines})
def delete_medicine(request, pk):
    medicine = get_object_or_404(Medicine, id=pk)
    medicine.delete()
    return redirect("medicine_list")

def submit_feedback(request):
    if request.method == "POST":
        message = request.POST.get("message")

        Feedback.objects.create(
            user=request.user,
            message=message,
        )
        return redirect("submit_feedback")   # stay on same page

    # ✅ Fetch feedback history
    feedbacks = Feedback.objects.filter(user=request.user).order_by("-created_at")

    return render(request, "patient_feedback.html", {
        "feedbacks": feedbacks
    })


def reply_feedback(request, id):
    fb = Feedback.objects.get(id=id)

    if request.method == "POST":
        reply = request.POST.get("reply")
        fb.reply = reply
        fb.save()
        return redirect("view_feedback")

    return redirect("view_feedback")

def feedback_list(request):
    feedbacks = Feedback.objects.all()
    return render(request, "feedback_list.html", {"feedbacks": feedbacks})

def doctor_viewpatients(request):
    patients = Patient.objects.all()
    return render(request, "doctor_viewpatients.html", {
        "patients": patients
    })

def book_appointment(request):
    patient = Patient.objects.get(admin=request.user)

    if request.method == "POST":
        doctor_id = request.POST.get("doctor")
        date = request.POST.get("appointment_date")
        description = request.POST.get("description")

        doctor = Doctor.objects.get(id=doctor_id)

        Appointment.objects.create(
            patient=patient,
            doctor=doctor,
            appointment_date=date,
            description=description
        )

        return redirect("patient_home")   # change as needed

    doctors = Doctor.objects.all()
    return render(request, "book_appointment.html", {
        "doctors": doctors
    })

def doctor_view_appointments(request):
    doctor = Doctor.objects.get(admin=request.user)
    appointments = Appointment.objects.filter(doctor=doctor)

    return render(request, "view_appointments.html", {
        "appointments": appointments
    })

def update_status(request, id, status):
    appointment = get_object_or_404(Appointment, id=id)
    if status in ['Pending', 'Approved', 'Rejected']:
        appointment.status = status
        appointment.save()
    return redirect("doctor_view_appointments")


@never_cache
def patient_viewappointments(request):
    patient = Patient.objects.get(admin=request.user)
    appointments = Appointment.objects.filter(patient=patient).select_related('doctor', 'doctor__admin').order_by(
        '-appointment_date')

    response = render(request, "patient_viewappointments.html", {
        "appointments": appointments
    })

    # Add no-cache headers
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'

    return response

def patient_view_doctors(request):
    doctors = Doctor.objects.all()
    return render(request, "patient_view_doctors.html", {
        "doctors": doctors
    })
def prescribe(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)

    # Only POST allowed
    if request.method == "POST":
        medicine = request.POST.get("medicine")
        note = request.POST.get("note")

        if not medicine:
            messages.error(request, "Medicine cannot be empty.")
            return redirect("doctor_view_appointments")

        Prescription.objects.create(
            appointment = appointment,
            doctor = appointment.doctor,
            patient = appointment.patient,
            medicine = medicine,
            note = note
        )

        appointment.status = "Completed"
        appointment.save()

        messages.success(request, "Prescription saved successfully!")
        return redirect("doctor_view_appointments")

    # ❌ No separate page, so redirect always
    return redirect("doctor_view_appointments")

@login_required
def doctor_view_prescriptions(request):
    doctor = Doctor.objects.get(admin=request.user)
    prescriptions = Prescription.objects.filter(doctor=doctor)
    return render(request, "view_prescriptions.html", {
        "prescriptions": prescriptions
    })
@login_required
def doctor_results(request):
    doctor = Doctor.objects.get(admin=request.user)
    patients = Patient.objects.all()  # you can filter to only patients assigned to this doctor

    if request.method == "POST":
        patient_id = request.POST.get('patient')
        title = request.POST.get('title')
        report_file = request.FILES.get('report_file')

        if patient_id and title and report_file:
            patient = Patient.objects.get(id=patient_id)
            Result.objects.create(
                doctor=doctor,
                patient=patient,
                title=title,
                report_file=report_file
            )
            return redirect('doctor_results')  # refresh the page to show updated list

    results = Result.objects.filter(doctor=doctor).order_by('-uploaded_at')
    return render(request, 'doctor_results.html', {'patients': patients, 'results': results})



@login_required
def patient_view_prescriptions(request):
    # Get the Patient instance for the logged-in user
    try:
        patient = Patient.objects.get(admin=request.user)

        # Get all prescriptions for this patient
        prescriptions = Prescription.objects.filter(
            patient=patient
        ).select_related('doctor', 'appointment').order_by('-created_at')

    except Patient.DoesNotExist:
        prescriptions = []

    context = {
        'prescriptions': prescriptions
    }
    return render(request, 'patient_view_prescriptions.html', context)


@login_required
def patient_view_results(request):
    # Get the Patient instance for the logged-in user
    try:
        patient = Patient.objects.get(admin=request.user)

        # Get all results for this patient
        results = Result.objects.filter(
            patient=patient
        ).select_related('doctor').order_by('-uploaded_at')

    except Patient.DoesNotExist:
        results = []

    context = {
        'results': results
    }
    return render(request, 'patient_view_results.html', context)