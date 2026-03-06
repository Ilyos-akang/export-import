from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import Empoly
from .resource import EmpolyModelResource

@admin.register(Empoly)
class EmpolyAdmin(ImportExportModelAdmin):
    resource_classes = [EmpolyModelResource] 
    
    list_display = ('first_name', 'last_name', 'age', 'monthly_salary')
    search_fields = ('first_name', 'last_name')
