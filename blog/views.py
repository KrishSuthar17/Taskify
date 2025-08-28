from django.shortcuts import render
from .models import Blog 
from .serializers import BlogSerializer
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
# viewsets is most powerfull this gives us to do crud opretions into single class insted of writing a multiple classes for crud

# Create your views here.

class BlogViewSet(viewsets.ModelViewSet):
    # use this exact name queryset
    queryset = Blog.objects.all() 
    serializer_class = BlogSerializer #create into json 
    permission_classes = [IsAuthenticatedOrReadOnly]