from django.db import models
from django.contrib.auth.models import User

class Case(models.Model):
    advocate = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    case_date = models.DateField()
    description = models.TextField()

    def __str__(self):
        return self.title
