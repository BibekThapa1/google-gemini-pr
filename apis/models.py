from django.db import models

# Create your models here.
class Question(models.Model):
    prompt = models.TextField()
    response = models.TextField()

    def __str__(self):
        return self.prompt[:50]
        