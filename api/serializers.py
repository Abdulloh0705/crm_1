from rest_framework import serializers
from .models import *
from api.models import Teacher


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username','email','password''phone_number']
        extra_kwargs = {"password":{"write_only":True}}
    def create(self,validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            phone_number=validated_data['phone_number']
        )
        return user
    def update(self,instance, validated_data):
        password = validated_data.pop('password',None)
        for key, value in validated_data.items():
            setattr(instance, key, value)
        if password:
            instance.set_password(password)
        instance.save()
        return instance
class TeacherSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username')
    email = serializers.EmailField(source='user.email')
    password = serializers.CharField(write_only=True,source='user.password')
    phone_number = serializers.CharField(source='user.phone_number')
    class Meta:
        model = Teacher
        fields = ['id','username','email','password','phone_number','full_name','salary,nationality','birth_date',
                  'accepted_at','group_info','id_series','jshshir','avatar']
    def create(self, validated_data):
        user = validated_data.pop('user')
        user = User.objects.create_user(**user)
        teacher = Teacher.objects.create(user=user,**validated_data)
        return teacher
    def update(self,instance,validated_data):
        user = validated_data.pop('user',None)
        if user :
            user_serializer = UserSerializer(instance.user,data=user,partial=True)
            if user_serializer.is_valid(raise_exception=True):
                user_serializer.save()
        for key, value in validated_data.items():
            setattr(instance, key, value)
        instance.save()
        return instance