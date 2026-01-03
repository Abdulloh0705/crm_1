from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet

from .models import User, Teacher
from api.serializers import LoginSerializer, TeacherSerializer
from rest_framework_simplejwt.tokens import RefreshToken

class LoginView(APIView):
    def post(self,request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            username = serializer.validated_data['username']
            password = serializer.validated_data['password']
            try:
                user = User.objects.get(username=username,password=password)
            except User.DoesNotExist:
                return Response({'message':'Username is incorrect'}, status=status.HTTP_400_BAD_REQUEST)
            if not user.check_password(password):
                return Response({'message':'Wrong password'}, status=status.HTTP_400_BAD_REQUEST)
            user_info = {
                "username":user.username,
                "email":user.email,
                "phone_number":user.phone_number,
            }
            if user.is_staff == user.is_superuser:
                role = 'admin'
            else:
                for staff in ['teacher','cook']:
                    relared_obj =  getattr(user,staff,None)
                    if relared_obj:
                        role = staff
                        user_info.update({
                            "id":relared_obj.id,
                            "full_name":relared_obj.full_name,
                            "nationality":relared_obj.nationality,
                            "salary":relared_obj.salary,
                            "group_info":relared_obj.group_info,
                            "id_series":relared_obj.id_series,
                            "jshshir":relared_obj.jshshir,
                            "birth_data":relared_obj.birth_data,
                            "accepted_at":relared_obj.accepted_at,
                            "avatar":relared_obj.url,
                        })
                        break
                    else:
                        role = None
            refresh = RefreshToken.for_user(user)
            return Response({
                "access":str(refresh.access_token),
                "refresh":str(refresh),
                "user":user_info,
                "role":role
            }, status=status.HTTP_200_OK)
class TeacherView(ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    def create(self,request,*args,**kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    def update(self,request,*args,**kwargs):
        teacher_instance = self.get_object()
        if 'password' in request.data:
            teacher_instance.user.set_password(request.data['password'])
        partial = kwargs.pop('partial',False)
        serializer = self.get_serializer(teacher_instance, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    def destroy(self, request, *args, **kwargs):
        teacher = self.get_object()
        teacher.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)