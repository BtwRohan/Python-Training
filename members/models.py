from django.db import models
class Member(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()

    city = models.CharField(max_length=100)

    MEMBERSHIP_CHOICES = [
        ('Monthly', 'Monthly'),
        ('Quarterly', 'Quarterly'),
        ('Yearly', 'Yearly'),
    ]

    membership = models.CharField(
        max_length=20,
        choices=MEMBERSHIP_CHOICES
    )

    def __str__(self):
        return self.name