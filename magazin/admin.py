from django.contrib import admin
from .models import Oluvchi

@admin.register(Oluvchi)
class OluvchiAdmin(admin.ModelAdmin):
    list_display = ('yosh1','yosh2','yosh3','yosh4','yosh5','yosh6','yosh7'
                    ,'yosh8','yosh9','yosh10','yosh11','yosh12','yosh13','yosh14',)



