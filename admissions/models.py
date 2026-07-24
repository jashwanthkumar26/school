from django.db import models

class Admission(models.Model):
    stu_name=models.CharField(max_length=50)
    stu_fname=models.CharField(max_length=50)
    stu_age=models.IntegerField()
    stu_dob=models.DateField()
    stu_email=models.EmailField() 
    
    def __str__(self):
        return self.stu_name
    def Meta():
        verbose_name="Admission"
        verbose_name_plural="Admissions"