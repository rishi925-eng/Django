from django.contrib import admin
from .models import Student

class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'roll_no', 'subject', 'marks')
    search_fields = ('name',)
    list_filter = ('subject',)

admin.site.register(Student, StudentAdmin)
