from django.contrib import admin
from .models import Admission
class AdmissionAdmin(admin.ModelAdmin):
    list_display=('id','stu_name','stu_fname','stu_age','stu_dob','stu_email')

admin.site.register(Admission,AdmissionAdmin)
# Register your models here.




