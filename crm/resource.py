from import_export import resources
from .models import Empoly
from import_export.admin import ImportExportModelAdmin

class EmpolyModelResource(resources.ModelResource):
    class Meta:
        model=Empoly
        fields=('id','first_name','last_name','age','monthly_salary')
        export_order=('id','first_name','last_name','age','monthly_salary')
        