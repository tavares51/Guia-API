from email import message
from django.http.response import JsonResponse
from rest_framework.parsers import JSONParser 
from rest_framework import status
from rest_framework.decorators import api_view
import smtplib
from email.mime.text import MIMEText
from django.shortcuts import render
from .models import Contact
from .serializer import ContactSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import viewsets

class ContactView(viewsets.ModelViewSet):
     queryset = Contact.objects.all()
     serializer_class = ContactSerializer
     def create(self, request, format=None):
          name = request.POST['name']
          lastname = request.POST['lastname']
          email = request.POST['email']
          phone = request.POST['phone']
          message = request.POST['message']
          try:
               de = "vhstavares@gmail.com"
               para = ["vh.st1503@outlook.com"]
               m = f"<strong>E-mail: {email}</strong><br><strong>Contato: {phone}</strong><br><br>Mensagem: {message}"
               msg = MIMEText(m, 'html', 'utf-8')
               msg['From'] = de
               msg['To'] = ', '.join(para)
               msg['Subject'] = "Mensagem de " + name + " " + lastname
               raw = msg.as_string()
               smtp = smtplib.SMTP_SSL('smtp.gmail.com', 465)
               smtp.login("vhstavares@gmail.com", 'qpqxluagadzbnysn')
               smtp.sendmail(de, para, raw)
               smtp.quit()
               print("Email Enviado")
               serializer = ContactSerializer(data=request.data)
               if serializer.is_valid():
                    serializer.save()
                    return Response(serializer.data, status=status.HTTP_201_CREATED)
               return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
          except Exception as ex:
               print("Algo deu Errado", ex)
               return Response({'message': str(ex)}, status=status.HTTP_400_BAD_REQUEST)
          