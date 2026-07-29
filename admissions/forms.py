from django import forms
class admissions(forms.Form):
    id=forms.IntegerField()
    stu_name=forms.CharField(max_length=225)
    stu_fname=forms.CharField(max_length=225)
    stu_age=forms.IntegerField()
    stu_dob=forms.DateField()
    stu_email=forms.EmailField()