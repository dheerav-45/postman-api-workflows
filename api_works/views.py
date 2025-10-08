from rest_framework.views import APIView 

from rest_framework.response import Response

from api_works.models import *

from api_works.serializers import *

from rest_framework import status

from django.contrib.auth import authenticate,login,logout

from rest_framework.authtoken.models import Token 

from rest_framework.permissions import IsAuthenticated,AllowAny 

from rest_framework.authentication import TokenAuthentication

class Registeration_api(APIView):

    def post(self,request):

        serializer=Register_Serializer(data=request.data)

        if serializer.is_valid():

            User.objects.create_user(**serializer.data)

            return Response(status=status.HTTP_201_CREATED)
        
        else:

            return Response({"Erorr":"Incorrect Data User Already IN Database OR Json Format is Incorrect"},status=status.HTTP_400_BAD_REQUEST)

class Login_Api(APIView):

    def post(self,request):

        username=request.data.get('username')

        password=request.data.get('password')

        user_obj=authenticate(request, username=username, password=password)

        if user_obj:

            login(request,user_obj)

            Token.objects.filter(user=user_obj).delete()

            # token=Token.objects.create(user_id=request.user.id)

            return Response(status=status.HTTP_201_CREATED)
        
        else :

            return Response({"Erorr":"Incorrect Data OR Json Format is Incorrect"},status=status.HTTP_400_BAD_REQUEST)

class Logout_Api(APIView):

    permission_classes=[IsAuthenticated]

    def post(self,request):

        token=Token.objects.filter(user_id=request.user).delete()

        return Response({"message": "Logout Successfully"}, status=status.HTTP_200_OK)
    
class Task_Create_List_Api(APIView):

    permission_classes=[IsAuthenticated]

    authentication_classes=[TokenAuthentication]

    def get(self,request):

        task=Task_Models.objects.filter(user_id=request.user).order_by('create_at')

        serializer=Task_Serializer(task, many=True)

        return Response(serializer.data,status=status.HTTP_201_CREATED)
    
    def post(self,request):

        serializers=Task_Serializer(data=request.data)

        if serializers.is_valid():

            Task_Models.objects.create(**serializers.data,user_id=request.user)

            return Response(serializers.data,status=status.HTTP_200_OK)
        
        else:

            return Response({"Erorr":"Incorrect Data OR Json Format is Incorrect"},status=status.HTTP_406_NOT_ACCEPTABLE)
        
class Task_Update_Retrive_Delete_Api(APIView):

    permission_classes=[IsAuthenticated]

    authentication_classes=[TokenAuthentication]

    def get(self,request,**kwargs):

        task_id=kwargs.get('pk')

        task=Task_Models.objects.get(id=task_id) 
    
        if task.user_id == request.user:

            serializer=Task_Serializer(task)

            return Response(serializer.data,status=status.HTTP_200_OK)

        else:

            return Response({"Erorr":"Incorrect Task Id OR Not Exist User Task Id"},status=status.HTTP_404_NOT_FOUND)

    def put(self,request,**kwargs):

        task_id=kwargs.get('pk')

        task=Task_Models.objects.get(id=task_id ,user_id=request.user)

        serializer=Task_Serializer(task, data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
        
        else:

            return Response({"Erorr":"Data Is Not Correct Format"},status=status.HTTP_406_NOT_ACCEPTABLE)

    def delete(self,request,**kwargs):

        task_id=kwargs.get('pk')

        task=Task_Models.objects.get(id=task_id ,user_id=request.user)

        task.delete()

        return Response({"massages":"sucessfuly deleted"},status=status.HTTP_200_OK)

#authtoken is completed 