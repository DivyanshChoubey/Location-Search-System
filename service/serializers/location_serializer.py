from rest_framework import serializers


class LocationSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=200)
    state = serializers.CharField(max_length=200)
    description = serializers.CharField(allow_blank=True, required=False)
