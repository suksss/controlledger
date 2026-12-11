from django.db import models

from assets.models import Severity


class Finding(models.Model):
    class Source(models.TextChoices):
        DOCUMENT = "document", "Document assessment"
        SERVICE = "service", "Port or service observation"
        CVE = "cve", "Software version match"
        DEPENDENCY = "dependency", "Dependency check"

    asset = models.ForeignKey("assets.Asset", on_delete=models.PROTECT, null=True, blank=True)
    control = models.ForeignKey("controls.Control", on_delete=models.PROTECT)
    source = models.CharField(max_length=16, choices=Source)
    summary = models.CharField(max_length=255)
    evidence = models.TextField(help_text="Verbatim excerpt or observed technical evidence.")
    severity = models.CharField(max_length=10, choices=Severity, blank=True)
    observed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(source="document") | models.Q(asset__isnull=False),
                name="technical_finding_has_asset",
            )
        ]

    def __str__(self):
        return self.summary
