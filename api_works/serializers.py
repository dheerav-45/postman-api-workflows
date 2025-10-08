from rest_framework import serializers

from api_works.models import *

class Register_Serializer(serializers.ModelSerializer):

    class Meta:

        model=User

        fields=['username','email','password']

class Task_Serializer(serializers.ModelSerializer):

    class Meta:

        model=Task_Models

        fields=['task_name','description','due_date']

        

        



