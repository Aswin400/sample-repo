from rest_framework import serializers
from .models import Product

class ProductSerializers(serializers.ModelSerializer) : 
    username = serializers.SerializerMethodField(read_only = True)
    class Meta : 
        model = Product
        fields = ['username','title','content' , 'price']


    def get_username(self,instance) : 
        request = self.context.get('request')
        return request.user.username
