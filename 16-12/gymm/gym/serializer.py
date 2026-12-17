from rest_framework import serializers
from .models import Gymmm

class GymSerializer(serializers.ModelSerializer) :

    class Meta:
        model = Gymmm
        fields = "__all__"