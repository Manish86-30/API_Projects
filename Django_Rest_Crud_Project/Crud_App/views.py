from django.shortcuts import render, redirect
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.renderers import JSONRenderer
from .models import Students
from .serializers import StudentSerializer
from rest_framework import viewsets
from rest_framework import generics
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404




@api_view(['GET'])
def tasklist(request):
    task = Students.objects.all()
    serializer = StudentSerializer(task, many=True)
    return Response(serializer.data)



@api_view(['GET'])
def taskdetail(request, id):
    task = get_object_or_404(Students, id=id)
    serializer = StudentSerializer(task, many=False)
    return Response(serializer.data)



@api_view(['GET', 'POST'])
def taskcreate(request):
    if request.method == 'GET':
        students = Students.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)



@api_view(['GET', 'PUT'])
def taskupdate(request, id):
    task = get_object_or_404(Students, id=id)

    if request.method == 'GET':
        serializer = StudentSerializer(task)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = StudentSerializer(instance=task, data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=200)
        return Response(serializer.errors, status=400)



@api_view(['GET', 'PATCH'])
def taskpartialupdate(request, id):
    task = get_object_or_404(Students, id=id)

    if request.method == 'GET':
        serializer = StudentSerializer(task)
        return Response(serializer.data)

    elif request.method == 'PATCH':
        serializer = StudentSerializer(
            instance=task,
            data=request.data,
            partial=True
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=200)
        return Response(serializer.errors, status=400)



@api_view(['GET', 'DELETE'])
def taskdelete(request, id):
    task = get_object_or_404(Students, id=id)

    if request.method == 'GET':
        serializer = StudentSerializer(task)
        return Response(serializer.data)

    if request.method == 'DELETE':
        task.delete()
        return Response({"message": "Task has been deleted!!"}, status=204)