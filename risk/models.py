from django.db import models

from assets.models import Severity


class RiskEntry(models.Model):
    class Status(models.TextChoices):
        OPEN = "open", "Open"
        TREATING = "treating", "In treatment"
        CLOSED = "closed", "Closed"

    asset = models.ForeignKey("assets.Asset", on_delete=models.PROTECT)
    description = models.TextField()
    owner = models.CharField(max_length=150)
    likelihood = models.CharField(max_length=10, choices=Severity, blank=True)
    impact = models.CharField(max_length=10, choices=Severity, blank=True)
    rating = models.CharField(max_length=10, choices=Severity, blank=True)
    treatment = models.TextField(blank=True)
    status = models.CharField(max_length=10, choices=Status, default=Status.OPEN)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.asset}: {self.description[:80]}"
