from django.contrib import admin
from .models import Users, Classes, Students, Teacher, Parents, Subjects, AdminUsers, Marks, StudentEvaluation, Chat,Institution

# Register models here to manage them in Django's admin panel
admin.site.register(Users)
admin.site.register(Classes)
admin.site.register(Students)
admin.site.register(Teacher)
admin.site.register(Parents)
admin.site.register(Subjects)
admin.site.register(Chat)
admin.site.register(AdminUsers)
admin.site.register(Institution)