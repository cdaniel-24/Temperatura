from rest_framework.response import Response
from rest_framework.views import APIView
from drf_yasg.utils import swagger_auto_schema
from .serializer import TemperaturaEntrada, TemperaturaSalida


class TemperaturaView(APIView):
    
    @swagger_auto_schema(
        operation_description="Confirma el funcionamiento del servicio de temperatura.",
        responses={200: "Servicio activo", 
                   400: "Ruta no encontrada"}
    )    
    def get(self, request):
        return Response({
            "mensaje": "Servicio de temperatura funcionando correctamente."
        })

    @swagger_auto_schema(
        operation_description="Registra un nuevo dato de temperatura y evalúa su estado.",
        request_body=TemperaturaEntrada,
        responses={201: TemperaturaSalida, 
                   400: "Datos inválidos"}
    )
    def post(self, request):
       
        zona = request.data.get("zona")
        temperatura = request.data.get("temperatura")
        fecha = request.data.get("fecha")
        hora = request.data.get("hora")

       
        if temperatura < 15:
            estado = "Baja"
        elif 15 <= temperatura <= 30:
            estado = "Normal"
        else:
            estado = "Alta"

        
        return Response({
            "zona": zona,
            "temperatura": temperatura,
            "fecha": fecha,
            "hora": hora,
            "estado": estado
        }, status=201)