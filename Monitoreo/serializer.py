from rest_framework import serializers

class TemperaturaEntrada(serializers.Serializer):
    zona = serializers.CharField(max_length=100, help_text="Nombre de la zona del cultivo")
    temperatura = serializers.FloatField(help_text="Valor en grados Celsius")
    fecha = serializers.DateField(help_text="Fecha del registro (YYYY-MM-DD)")
    hora = serializers.TimeField(help_text="Hora del registro (HH:MM:SS)")

class TemperaturaSalida(serializers.Serializer):
    zona = serializers.CharField()
    temperatura = serializers.FloatField()
    fecha = serializers.DateField()
    hora = serializers.TimeField()
    estado = serializers.CharField(help_text="Clasificación: Baja, Normal o Alta")