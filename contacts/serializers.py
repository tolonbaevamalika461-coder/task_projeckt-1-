from rest_framework import serializers
from .models import Contact


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = '__all__'

    def validate_name(self, value):
        if value.strip() == '':
            raise serializers.ValidationError('Имя не должно быть пустым!')
        return value