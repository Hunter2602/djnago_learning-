from django.contrib import admin
from .models import Service
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('service_title', 'service_icon', 'service_desc')
admin.site.register(Service, ServiceAdmin)