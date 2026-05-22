from django.db import models


class CheckHistory(models.Model):
    CATEGORY_CHOICES = [
        ('algebra', 'Algebra'),
        ('equation', 'Tenglama'),
        ('derivative', 'Hosila'),
        ('integral', 'Integral'),
        ('differential', 'Differensial tenglama'),
        ('simplify', 'Soddalashtirish'),
    ]

    expression = models.TextField()
    user_answer = models.TextField()
    correct_answer = models.TextField()
    is_correct = models.BooleanField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    steps = models.JSONField(default=list, blank=True)
    error_step = models.IntegerField(null=True, blank=True)
    recommendation = models.TextField(blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Check histories'

    def __str__(self) -> str:
        status = "✓" if self.is_correct else "✗"
        return f"{status} {self.category}: {self.expression[:50]}"
