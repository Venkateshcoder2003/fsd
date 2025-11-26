from django.contrib import admin
from .models import Student, Subject  

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('usn', 'name', 'subject_code', 'cie_marks')
    search_fields = ('usn', 'name')
    list_filter = ('subject_code',)
