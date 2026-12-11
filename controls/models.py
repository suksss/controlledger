from django.db import models


class Control(models.Model):
    framework = models.CharField(max_length=100, help_text="Include the standard edition.")
    reference = models.CharField(max_length=50)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["framework", "reference"], name="unique_framework_control")
        ]

    def __str__(self):
        return f"{self.framework} {self.reference} — {self.title}"
