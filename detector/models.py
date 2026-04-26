from django.db import models
import uuid


# =========================
# PERSON MODEL
# =========================
class Person(models.Model):
    name = models.CharField(max_length=200)
    age = models.IntegerField()
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=15, unique=True)  # 🔒 unique identity

    def __str__(self):
        return f"{self.name} ({self.phone})"


# =========================
# CASE MODEL
# =========================
class Case(models.Model):

    # Violation type (extensible later)
    VIOLATION_CHOICES = [
        ('DRUNK_DRIVING', 'Drunk Driving'),
    ]

    # Payment status
    PAYMENT_STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('PAID', 'Paid'),
    ]

    # Case lifecycle
    CASE_STATUS_CHOICES = [
        ('OPEN', 'Open'),
        ('CLOSED', 'Closed'),
    ]

    case_id = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True
    )

    person = models.ForeignKey(
        Person,
        on_delete=models.CASCADE,
        related_name='cases'
    )

    violation_type = models.CharField(
        max_length=50,
        choices=VIOLATION_CHOICES,
        default='DRUNK_DRIVING'
    )

    iris_image = models.ImageField(
        upload_to='iris_images/'
    )

    live_image = models.ImageField(
        upload_to='live_images/'
    )

    fine_amount = models.IntegerField(
        default=5000
    )

    payment_status = models.CharField(
        max_length=10,
        choices=PAYMENT_STATUS_CHOICES,
        default='PENDING'
    )

    case_status = models.CharField(
        max_length=10,
        choices=CASE_STATUS_CHOICES,
        default='OPEN'
    )

    police_registered = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.case_id} - {self.person.name}"

    class Meta:
        ordering = ['-created_at']
