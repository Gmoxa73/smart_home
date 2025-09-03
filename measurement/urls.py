from django.urls import path

from .views import SensorRetrieveUpdateDestroyAPIView, SensorListCreateAPIView, \
    MeasurementCreateAPIView

urlpatterns = [
    # TODO: зарегистрируйте необходимые маршруты
    path('sensors/', SensorListCreateAPIView.as_view(), name='sensor-list-create'),
    path('sensors/<int:pk>/', SensorRetrieveUpdateDestroyAPIView.as_view(), name='sensor-detail'),
    path('sensors/<int:sensor_pk>/measurements/', MeasurementCreateAPIView.as_view(),
         name='sensor-measurements-create'),
]
