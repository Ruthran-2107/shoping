from django.contrib import admin
from .models import *

# class CateAdmin(admin.ModelAdmin):
#     list_display=['name','image','descrption']
# admin.site.register(categeroy,CateAdmin)
    


admin.site.register(categeroy)
admin.site.register(product)