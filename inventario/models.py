from django.db import models
from django.contrib.auth.models import User
from datetime import timedelta, date
import uuid

class Equipamento(models.Model):
    STATUS_CHOICES = [
        ('Disponível', 'Disponível'),
        ('Em Manutenção', 'Em Manutenção'),
        ('Quebrado', 'Quebrado'),
    ]

    nome = models.CharField(max_length=100)
    modelo = models.CharField(max_length=100) # Voltou a ser um texto simples
    numero_serie = models.CharField(max_length=50, unique=True, blank=True) # Continua automático
    laboratorio_destino = models.CharField(max_length=100)
    data_recebimento = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Disponível')
    data_proxima_manutencao = models.DateField(null=True, blank=True)

    def atualizar_status(self, novo_status):
        self.status = novo_status
        self.save()

    def alerta_vencimento(self):
        if self.data_proxima_manutencao:
            dias_restantes = (self.data_proxima_manutencao - date.today()).days
            return 0 <= dias_restantes <= 5
        return False

    def save(self, *args, **kwargs):
        if not self.numero_serie:
            self.numero_serie = f"SENAI-{uuid.uuid4().hex[:6].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.nome} - {self.numero_serie}"

class Manutencao(models.Model):
    TIPO_CHOICES = [
        ('Preventiva', 'Preventiva'),
        ('Corretiva', 'Corretiva'),
    ]

    equipamento = models.ForeignKey(Equipamento, on_delete=models.CASCADE, related_name='manutencoes')
    tecnico = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    descricao = models.TextField()
    data_realizacao = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if self.tipo == 'Corretiva':
            self.equipamento.atualizar_status('Em Manutenção')
        elif self.tipo == 'Preventiva':
            self.equipamento.atualizar_status('Disponível')
            self.equipamento.data_proxima_manutencao = date.today() + timedelta(days=180)
            self.equipamento.save()

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.tipo} - {self.equipamento.nome}"