from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth.models import User
# Create your views here.
class Signup(APIView):
    def post(self,request):
        username = request.data.get('username')
        email = request.data.get('email')
        password = request.data.get('password')
        if not username or not password:
            return Response({'ERROR':'USERNAME AND PASSWORD IS REQUIRED'},status=400)
        if User.objects.filter(username=username):
            return Response({'MESSAGE':'USERNAME ALREADY EXIST'},status=400)
        if User.objects.filter(password=password):
            return Response({'MESSAGE':'PASSWORD ALREADY EXIST'},status=400)
        user = User.objects.create_user(username=username,email=email,password=password)
        return Response({'MESSAGE':'USER CREATED SUCCESSFULLY'},status=200)
        
            
