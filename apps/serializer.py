from rest_framework import serializers
from .models import ModelProduct, Review


class ReviewSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Review
        fields = ["id", "user", "rating", "text", "created_at", "updated_at"]


class ModelProductSerializer(serializers.ModelSerializer):
    reviews = ReviewSerializer(many=True, read_only=True)

    class Meta:
        model = ModelProduct
        fields = ["id", "name", "description", "reviews"]
