from django.http import HttpResponse, JsonResponse
from django.shortcuts import render

# ------------------------
# Template Views
# ------------------------

def patient_home(request):
    return render(request, "patient.html")

def patient_details(request):
    return render(request, "patient_details.html")

def patient_report(request):
    return render(request, "patient_report.html")

def patient_bill(request):
    return render(request, "patient_bill.html")


# ------------------------
# REST API Views
# ------------------------

def patient_api(request):
    return JsonResponse({
        "message": "Welcome to Patient API"
    })


def patient_details_api(request):
    return JsonResponse({
        "patient_id": "P201",
        "patient_name": "Rahul Sharma",
        "age": 28,
        "gender": "Male",
        "disease": "Viral Fever"
    })


def add_patient(request):
    if request.method == "POST":
        return JsonResponse({
            "message": "Patient Added Successfully"
        })
    return JsonResponse({"error": "Only POST Method Allowed"})


def update_patient(request):
    if request.method == "PUT":
        return JsonResponse({
            "message": "Patient Updated Successfully"
        })
    return JsonResponse({"error": "Only PUT Method Allowed"})


def delete_patient(request):
    if request.method == "DELETE":
        return JsonResponse({
            "message": "Patient Deleted Successfully"
        })
    return JsonResponse({"error": "Only DELETE Method Allowed"})


# ------------------------
# Dynamic URLs
# ------------------------

def patient_id(request, id):
    return HttpResponse(f"Patient ID : {id}")


def patient_name(request, name):
    return HttpResponse(f"Patient Name : {name}")