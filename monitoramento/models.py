from django.db import models
from django.utils import timezone

TURNO_CHOICES = [
    ('manha', 'Manhã'),
    ('tarde', 'Tarde'),
    ('noite', 'Noite'),
    ('madrugada', 'Madrugada'),
]

class Medicao(models.Model):
    data_hora = models.DateTimeField(default=timezone.now, verbose_name="Data/Hora")
    turno = models.CharField(max_length=20, choices=TURNO_CHOICES, verbose_name="Turno")
    pressao_sistolica = models.IntegerField(null=True, blank=True, verbose_name="Pressão Sistólica (mmHg)")
    pressao_diastolica = models.IntegerField(null=True, blank=True, verbose_name="Pressão Diastólica (mmHg)")
    glicemia = models.IntegerField(null=True, blank=True, verbose_name="Glicemia (mg/dL)")
    batimentos = models.IntegerField(null=True, blank=True, verbose_name="Batimentos (BPM)")
    saturacao = models.IntegerField(null=True, blank=True, verbose_name="Saturação (%)")
    observacao = models.TextField(blank=True, max_length=200, verbose_name="Observação")

    class Meta:
        ordering = ['-data_hora']
        verbose_name = "Medição"
        verbose_name_plural = "Medições"

    def __str__(self):
        return f"{self.data_hora.strftime('%d/%m %H:%M')} - {self.get_turno_display()}"

    def tem_alerta_glicemia(self):
        return self.glicemia is not None and (self.glicemia < 70 or self.glicemia > 180)

    def tem_alerta_pressao(self):
        return (self.pressao_sistolica is not None and self.pressao_sistolica > 180) or \
               (self.pressao_diastolica is not None and self.pressao_diastolica > 110)

    def tem_alerta_batimentos(self):
        return self.batimentos is not None and (self.batimentos < 60 or self.batimentos > 100)

    def tem_alerta_saturacao(self):
        return self.saturacao is not None and self.saturacao < 95

    def tem_algum_alerta(self):
        return (self.tem_alerta_glicemia() or self.tem_alerta_pressao() or
                self.tem_alerta_batimentos() or self.tem_alerta_saturacao())

    def get_nivel_alerta(self):
        if self.tem_algum_alerta():
            if self.tem_alerta_saturacao() and self.saturacao < 90:
                return 'grave'  # Vermelho forte
            elif self.tem_alerta_glicemia() and (self.glicemia < 70 or self.glicemia > 250):
                return 'grave'
            return 'medio'  # Amarelo
        return 'normal'