from django.shortcuts import render
from .models import Notes
from .serializers import NoteSerializer
from rest_framework.response import Response
from rest_framework.decorators import APIView


# Create your views here.
class NotesList(APIView):

    def get(self,request):
        notes=Notes.objects.all()
        serializer= NoteSerializer(notes,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        notes=Notes.objects.all()
        serializer=NoteSerializer(notes,data=request.data,many=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
