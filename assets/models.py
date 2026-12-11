from django.db import models


class Severity(models.TextChoices):
    LOW = "low", "Low"
    MEDIUM = "medium", "Medium"
    HIGH = "high", "High"
    CRITICAL = "critical", "Critical"


class Asset(models.Model):
    name = models.CharField(max_length=150)
    owner = models.CharField(max_length=150)
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    url = models.URLField(blank=True)
    business_criticality = models.CharField(max_length=10, choices=Severity)
    exposure = models.CharField(max_length=10, choices=Severity, blank=True, editable=False)
    severity = models.CharField(max_length=10, choices=Severity, blank=True, editable=False)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(ip_address__isnull=False) | ~models.Q(url=""),
                name="asset_has_ip_or_url",
            )
        ]

    def __str__(self):
        return self.name
