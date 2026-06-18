from django.contrib import admin

from .models import Task
from .models import SubTask
from .models import Category



class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)


class TaskAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title', 'categories')
    list_filter = ('status', 'deadline')
    ordering = ('-created_at',)


class SubTaskAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title', 'task')
    list_filter = ('status', 'deadline')



# Register your models here.
admin.site.register(Task, TaskAdmin)
admin.site.register(SubTask, SubTaskAdmin)
admin.site.register(Category, CategoryAdmin)