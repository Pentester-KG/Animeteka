from django.shortcuts import render
from .models import AnimeSeries, Genre
from rest_framework import generics
from .serializers import AnimeSeriesSerializer

# Create your views here.


class AnimeSeriesList(generics.ListAPIView):
    queryset = AnimeSeries.objects.all()
    serializer_class = AnimeSeriesSerializer


class AnimeSeriesDetail(generics.RetrieveAPIView):
    queryset = AnimeSeries.objects.all()
    serializer_class = AnimeSeriesSerializer
    lookup_field = 'id'



