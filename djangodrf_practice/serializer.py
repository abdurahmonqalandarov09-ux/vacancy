from rest_framework.serializers import ModelSerializer
from .models import *

class PostSerializer(ModelSerializer):
    class Meta:
        model = Vacancy
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'user', 'is_active']




class RequestSerializer(ModelSerializer):
    class Meta:
        model =  Request
        fields = '__all__'
        read_only_fields = ['user', 'vacancy', 'created_at']