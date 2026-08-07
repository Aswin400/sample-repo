from rest_framework import permissions
from rest_framework.response import Response
from .models import Product
from rest_framework import generics
from .serilizers import ProductSerializers
from rest_framework.exceptions import PermissionDenied
from django.contrib.auth.models import User 
from rest_framework import status

class ProductListView(generics.ListAPIView) : 
    queryset = Product.objects.all()
    serializer_class = ProductSerializers
    permission_classes = [permissions.IsAuthenticated]

    #def get(self,request,*args,**kwargs) : 
        #user = request.user

        #if user.is_staff and user.has_perm('api.view_product') : 
            #return super().get(request,*args,**kwargs)

        #raise PermissionDenied("The PermissionDenied")

    #def get(self,request,*args,**kwargs) :
        #user_name = user.objects.all()
        #list_user = []
        #for i in user_name : 
            #list_user.append(i.username)

        #User = request.user
        #print(f'all user : {list_user}')
        #print(str(User))

        #if  str(User) in list_user : 
            #return super().get(request,*args,**kwargs)

        #raise PermissionDenied('The PermissionDenied')

    #def get(self,request,*args,**kwargs) : 
        #user = request.user.id
        #user_obj  = User.objects.filter(id = user) 
        #if user_obj : 
            #return super().get(request,*args,**kwargs)

        #raise PermissionDenied("the permissiondenied")


class ProductCreateView(generics.CreateAPIView) : 

    queryset = Product.objects.all()
    serializer_class = ProductSerializers
    permission_classes = [permissions.IsAuthenticated]

    #def create(self,request,*args,**kwargs) : 
        #serializer = self.get_serializer(data = request.data)
        #serializer.is_valid(raise_exception = True)

        ##if title == 'hello world' : 
           # raise PermissionDenied(f'{title} this title is not allowed')

        #serializer.save()

        #return Response(serializer.data,status=status.HTTP_201_CREATED,headers=self.get_success_headers(serializer.data))

    def perform_create(self, serializer):
        title = serializer.validated_data.get('title')

        if 'hello' in title or title is None : 
            raise PermissionDenied("the permission denied")

        return super().perform_create(serializer)

class ProductUpdateView(generics.UpdateAPIView,generics.RetrieveAPIView) : 
    queryset = Product.objects.all()
    serializer_class = ProductSerializers
    permission_classes = [permissions.IsAuthenticated]

    def update(self,request,pk,*args,**kwargs) : 
        title = request.data.get('title')
        instance_title = Product.objects.get(id = pk)
        print(instance_title)

        if title == instance_title.title : 
            return super().update(request,*args,**kwargs)
        
        raise PermissionDenied('not allowed')
