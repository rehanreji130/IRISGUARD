from django.urls import path
from . import views

urlpatterns = [

    # Home
    path("", views.index, name="index"),

    # Case registration
    path("register-case/", views.register_case, name="register_case"),

    # User login & dashboard
    path("user-login/", views.user_login, name="user_login"),
    path("user-dashboard/", views.user_dashboard, name="user_dashboard"),

    # ✅ USER PAY FINE (DEMO)
    path("pay-fine/<uuid:case_id>/", views.user_pay_fine, name="user_pay_fine"),

    # Police login & dashboard
    path("police-login/", views.police_login, name="police_login"),
    path("police-dashboard/", views.police_dashboard, name="police_dashboard"),

    # 🔥 NEW: Police full case list page
    path("police-cases/", views.police_cases, name="police_cases"),

    # Police actions
    path(
        "validate-payment/<uuid:case_id>/",
        views.validate_payment,
        name="validate_payment"
    ),
    path(
        "close-case/<uuid:case_id>/",
        views.close_case,
        name="close_case"
    ),
]
