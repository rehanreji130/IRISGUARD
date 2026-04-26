import base64
import cv2
import numpy as np

from django.shortcuts import render, redirect
from django.core.files.base import ContentFile
from django.contrib import messages

from .model_predict import predict_drunk
from .models import Person, Case


# =====================================================
# INDEX (Navigation only)
# =====================================================
def index(request):
    return render(request, "detector/index.html")


# =====================================================
# POLICE LOGIN
# =====================================================
def police_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if username == "police" and password == "police123":
            request.session["police"] = True
            return redirect("police_dashboard")

        messages.error(request, "Invalid police credentials")
        return redirect("index")

    return render(request, "detector/police_login.html")


# =====================================================
# POLICE DASHBOARD (Prediction happens here)
# =====================================================
def police_dashboard(request):
    if not request.session.get("police"):
        return redirect("index")

    result = None

    if request.method == "POST" and request.FILES.get("image"):
        image_file = request.FILES["image"]
        image_bytes = image_file.read()

        image = cv2.imdecode(
            np.frombuffer(image_bytes, np.uint8),
            cv2.IMREAD_COLOR
        )

        if image is not None:
            result = predict_drunk(image)

            if result == "DRUNK":
                request.session["iris_image"] = image_bytes.hex()
                request.session["drunk_detected"] = True
            else:
                request.session["drunk_detected"] = False

    return render(request, "detector/police_dashboard.html", {
        "result": result
    })


# =====================================================
# NEW: POLICE CASE LIST PAGE
# =====================================================
def police_cases(request):
    if not request.session.get("police"):
        return redirect("index")

    cases = Case.objects.all()

    return render(request, "detector/police_cases.html", {
        "cases": cases
    })


# =====================================================
# REGISTER CASE (Only after DRUNK)
# =====================================================
def register_case(request):
    if not request.session.get("drunk_detected"):
        return redirect("police_dashboard")

    iris_hex = request.session.get("iris_image")

    if not iris_hex:
        return redirect("police_dashboard")

    if request.method == "POST":
        name = request.POST.get("name")
        phone = request.POST.get("phone")
        age = request.POST.get("age")

        live_data = request.POST.get("live_image")
        if not live_data:
            messages.error(request, "Live image is required")
            return redirect("register_case")

        person, _ = Person.objects.get_or_create(
            phone=phone,
            defaults={"name": name, "age": age}
        )

        iris_image = ContentFile(bytes.fromhex(iris_hex), name="iris.png")

        _, imgstr = live_data.split(";base64,")
        live_image = ContentFile(base64.b64decode(imgstr), name="live.png")

        Case.objects.create(
            person=person,
            iris_image=iris_image,
            live_image=live_image,
            fine_amount=5000,
            payment_status="PENDING",
            case_status="OPEN"
        )

        request.session.pop("iris_image", None)
        request.session.pop("drunk_detected", None)

        messages.success(request, "Case registered successfully")
        return redirect("police_dashboard")

    return render(request, "detector/register_case.html", {"fine_amount": 5000})


# =====================================================
# USER LOGIN
# =====================================================
def user_login(request):
    if request.method == "POST":
        phone = request.POST.get("phone")

        if not Person.objects.filter(phone=phone).exists():
            messages.error(request, "No cases found for this phone number")
            return redirect("user_login")

        request.session["user_phone"] = phone
        return redirect("user_dashboard")

    return render(request, "detector/user_login.html")


# =====================================================
# USER DASHBOARD
# =====================================================
def user_dashboard(request):
    phone = request.session.get("user_phone")
    if not phone:
        return redirect("index")

    cases = Case.objects.filter(person__phone=phone)

    return render(request, "detector/user_dashboard.html", {
        "cases": cases
    })


# =====================================================
# POLICE ACTIONS
# =====================================================
def validate_payment(request, case_id):
    if not request.session.get("police"):
        return redirect("index")

    case = Case.objects.get(case_id=case_id)
    case.payment_status = "PAID"
    case.save()

    return redirect("police_cases")


def close_case(request, case_id):
    if not request.session.get("police"):
        return redirect("index")

    case = Case.objects.get(case_id=case_id)
    case.case_status = "CLOSED"
    case.save()

    return redirect("police_cases")


# =====================================================
# USER PAY FINE (DEMO)
# =====================================================
def user_pay_fine(request, case_id):
    phone = request.session.get("user_phone")
    if not phone:
        return redirect("index")

    case = Case.objects.get(case_id=case_id)

    if case.person.phone != phone:
        return redirect("user_dashboard")

    case.payment_status = "PAID"
    case.save()

    messages.success(request, "Fine payment successful (Demo)")
    return redirect("user_dashboard")
