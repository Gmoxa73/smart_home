# TODO: опишите необходимые обработчики, рекомендуется использовать generics APIView классы:
# TODO: ListCreateAPIView, RetrieveUpdateAPIView, CreateAPIView
from rest_framework import generics, status
from rest_framework.response import Response
from .models import Sensor, TemperatureMeasurement
from .serializers import SensorSerializer, SensorDetailSerializer, TemperatureMeasurementSerializer


# 1) Список и создание датчиков
class SensorListCreateAPIView(generics.ListCreateAPIView):
    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer

    def perform_create(self, serializer):
        serializer.save()

    def get_serializer_class(self):
        # По умолчанию краткая информация
        return SensorSerializer

# 2) Получение, обновление датчика (и удаление)
class SensorRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Sensor.objects.all()

    def get_serializer_class(self):
        return SensorDetailSerializer


# 3) Добавление измерения к датчику
class MeasurementCreateAPIView(generics.CreateAPIView):
    serializer_class = TemperatureMeasurementSerializer

    def post(self, request, *args, **kwargs):
        sensor_pk = kwargs.get('sensor_pk')
        try:
            sensor = Sensor.objects.get(pk=sensor_pk)
        except Sensor.DoesNotExist:
            return Response({'detail': 'Sensor not found.'}, status=status.HTTP_404_NOT_FOUND)

        temperature = request.data.get('temperature')
        if temperature is None:
            return Response({'temperature': 'This field is required.'}, status=status.HTTP_400_BAD_REQUEST)

        measurement = TemperatureMeasurement.objects.create(
            sensor=sensor,
            temperature=temperature
        )
        serializer = TemperatureMeasurementSerializer(measurement)
        return Response(serializer.data, status=status.HTTP_201_CREATED)