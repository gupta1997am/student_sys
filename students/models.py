from django.db import models

class Students(models.Model):
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    course_name = models.CharField(max_length=100)
    marks = models.CharField(max_length=100)

    def __str__(self):
        return self.name