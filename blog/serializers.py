from rest_framework import serializers
from .models import Blog

class BlogSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields = '__all__' # use this where we need all columns
        # fields = ['id', 'title', 'content']  use this when we need specific fields

