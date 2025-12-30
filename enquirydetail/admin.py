from django.contrib import admin
from .models import EnquiryDetail


class EnquiryDetailAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'website','message','image')


admin.site.register(EnquiryDetail, EnquiryDetailAdmin)