from django.contrib import admin
from .models import Medicao

@admin.register(Medicao)
class MedicaoAdmin(admin.ModelAdmin):
    list_display = ['data_hora', 'turno', 'pressao_sistolica', 'pressao_diastolica', 'glicemia', 'batimentos', 'saturacao', 'tem_algum_alerta']
    list_filter = ['turno', 'data_hora']
    search_fields = ['observacao']