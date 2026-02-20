from django.contrib import admin

# Register your models here.
from .models import Student,Subject,Result,UploadedResultFile

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['roll_number','semester']
@admin.register(Subject)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name','description']
@admin.register(Result)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['marks_obtained','max_marks']
@admin.register(UploadedResultFile)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['file']