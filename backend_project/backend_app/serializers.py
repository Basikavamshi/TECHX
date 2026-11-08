from rest_framework.serializers import ModelSerializer,SerializerMethodField
from rest_framework import serializers
from .models import Product,ProductSpecification,ProductImage,SpecificationType,User,ProductSpecification


class SpecTypeSerilaizer(ModelSerializer):
    class Meta:
        model=SpecificationType
        fields="__all__"


class SpecSerilaizer(ModelSerializer):
   
    class Meta:
        model=ProductSpecification
        fields=["value"]
class ProductImageSerializer(ModelSerializer):
    class Meta:
        model=ProductImage
        fields=['image_url']


class ProductSerializer(ModelSerializer):
    
    specs=serializers.SerializerMethodField()
    img=serializers.SerializerMethodField()
    full_specs=serializers.SerializerMethodField()
    available_variants=serializers.SerializerMethodField()
    availble_colors=serializers.SerializerMethodField()
    brand_name=serializers.CharField(source='brand.name')
    
    class Meta:
        model=Product
        fields='__all__'

    def get_specs(self,obj):
        
        return [{spec.spec_type.name: spec.value} for spec in obj.specifications.all()]
    
    def get_img(self,obj):
        
        return [img.image_url for img in obj.images.all()]

    def get_full_specs(self,obj):

        for i in obj.full_specs:
            print(i)
        
        return [{section.section.title:[{items.key:items.value} for items in section.section_items.all()],"variants":[section.variant.variant_name]} for section in obj.full_specs if section.variant]

    def get_available_variants(self,obj):
        variants={}
        for config in obj.ProductConfiguration.all():
            variants[config.variant.id]={
                "id":config.variant.id,
                "variant_name":config.variant.variant_name,
            }
            
        
        return variants

    def get_availble_colors(self,obj):
        colors={}
        for config in obj.ProductConfiguration.filter(variant=self.context.get("variant")):
            colors[config.color.id]={
                "id":config.color.id,
                "color":config.color.color_name
            }

        return colors
   
        
     
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    conform_password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password','conform_password']

    def create(self, validated_data):
        print(validated_data)
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user
        

    
