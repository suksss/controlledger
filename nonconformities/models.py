from django.conf import settings
from django.db import models


class NonConformity(models.Model):
    class Status(models.TextChoices):
        PROPOSED = "proposed", "Proposed"
        OPEN = "open", "Open"
        ACKNOWLEDGED = "acknowledged", "Acknowledged"
        CLOSED = "closed", "Closed"

    finding = models.OneToOneField("assessments.Finding", on_delete=models.PROTECT)
    status = models.CharField(max_length=16, choices=Status, default=Status.PROPOSED)
    proposed_at = models.DateTimeField(auto_now_add=True)
    confirmed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, blank=True, null=True
    )
    confirmed_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=(
                    models.Q(status="proposed", confirmed_by__isnull=True, confirmed_at__isnull=True)
                    | models.Q(
                        status__in=["open", "acknowledged", "closed"],
                        confirmed_by__isnull=False,
                        confirmed_at__isnull=False,
                    )
                ),
                name="nc_status_matches_confirmation",
            )
        ]

    def __str__(self):
        return f"{self.finding} ({self.get_status_display()})"
