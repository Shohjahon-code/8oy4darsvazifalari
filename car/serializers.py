from rest_framework import serializers

from .models import Car, Category


class CarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Car
        fields = ('id', 'name', 'color', 'is_completed')
        read_only_fields = ('id',)

    def validate_name(self, value):
        if not value.istitle():
            raise serializers.ValidationError("Bosh harfi katta bolish kerak!")
        
        if not value.isalpha():
            raise serializers.ValidationError("Faqat harflardan bolish shart!")
        
        return value
    

    def validate_color(self, value):
        if not value.istitle():
            raise serializers.ValidationError("Bosh harfi katta bolish kerak!")
        
        if not value.isalpha():
            raise serializers.ValidationError("Faqat harflardan bolish shart!")
        
        return value
    

    def validate_is_completed(self, value):
        if value is False:
            raise serializers.ValidationError("is_completed True bolishi shart!")
        
        return value
        


class CarSerializerAdmin(serializers.ModelSerializer):
    class Meta:
        model = Car
        fields = ('id', 'name', 'is_completed')
        read_only_fields = ('id',)







class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'name', 'kind', 'made_in')

    def validate_name(self, value):
        if not value.istitle():
            raise serializers.ValidationError("Bosh harfi katta bolish kerak!")
        
        if not value.isalpha():
            raise serializers.ValidationError("Faqat harflardan bolish shart!")
        
        return value
    

    def validate_kind(self, value):
        if not value.isalpha():
            raise serializers.ValidationError("Faqat harflardan bolish shart!")
        
        return value
    

    def validate_made_in(self, value):
        if not value.istitle():
            raise serializers.ValidationError("Bosh harfi katta bolish kerak!")
        
        if not value.isalpha():
            raise serializers.ValidationError("Faqat harflardan bolish shart!")
        return value
        

class CategorySerializerAdmin(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'name', 'made_in')
        read_only_fields = ('id',)