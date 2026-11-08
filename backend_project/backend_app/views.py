from django.shortcuts import render
from rest_framework import mixins, viewsets
from django.http import HttpResponse
from .models import Product, ProductColor, ProductConfiguration,ProductSpecification,ProductAssignmentSecion,ProductVariant,ProductImage
from .serializers import ProductSerializer,SpecSerilaizer
from .pagination import CustomPagination
from django.db.models import Q, Prefetch
from rest_framework.filters import SearchFilter,OrderingFilter
from .ProductFilter import ProductFilter
from rest_framework.views import APIView
from rest_framework.response import Response
from .elasticsearch_client import es
from .utils import extracting_query_params
from django.contrib.auth import authenticate
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.exceptions import AuthenticationFailed
from .serializers import RegisterSerializer
from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.conf import settings
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.contrib.auth.tokens import PasswordResetTokenGenerator


# Create your views here.



class Products_Template(viewsets.ReadOnlyModelViewSet):
    queryset=Product.objects.all()
    serializer_class=ProductSerializer
    pagination_class=CustomPagination
    filter_backends=[SearchFilter,OrderingFilter]
    search_fields=['name','brand__name']
    ordering_fields=['name','price']
    ordering = ['-price']
    def get_queryset(self):
        data=Product.objects.all()
        brand_name=self.request.query_params.get('brand')
        feature_name=self.request.query_params.get('feature')
        min_price=self.request.query_params.get('min_price')
        max_price=self.request.query_params.get('max_price')
        tags=self.request.query_params.get('tags')
        product_filter=ProductFilter(data, brand_name, feature_name, min_price, max_price, tags)
        return product_filter.apply_filter()
        



class ProductSearchView(APIView):
    def get(self, request):
        search = request.GET.get("search", "")
        search_after = request.GET.getlist("search_after")
        brand = request.GET.getlist("brand")
        min_price = request.GET.get("min_price")
        max_price = request.GET.get("max_price")
        sort = request.GET.get("sort", "price_asc")

        must_query = []
        filter_query = []

        # 🔥 NLP
        clean_query, filters = extracting_query_params(search)

        if clean_query:
            search = clean_query

        if filters:
            min_price = filters.get("price__gte", min_price)
            max_price = filters.get("price__lte", max_price)

        # 🔍 Search
        if search:
            must_query.append({
                "multi_match": {
                    "query": search,
                    "fields": ["name^3", "brand", "category"],
                    "fuzziness": "AUTO"
                }
            })
        else:
            must_query.append({"match_all": {}})

        # 🎯 Brand filter
        if brand:
            filter_query.append({
                "terms": {"brand.keyword": brand}
            })

        # 💰 Price filter
        if min_price or max_price:
            range_filter = {}
            if min_price:
                range_filter["gte"] = int(min_price)
            if max_price:
                range_filter["lte"] = int(max_price)

            filter_query.append({
                "range": {"price": range_filter}
            })

        # 🔽 Sorting
        sort_config = [
            {"_score": "desc"},
            {"price": "asc"},
            {"id": "asc"}
        ]

        if sort == "price_desc":
            sort_config = [{"price": "desc"}, {"id": "asc"}]

        elif sort == "name_asc":
            sort_config = [{"name.keyword": "asc"}, {"id": "asc"}]

        elif sort == "name_desc":
            sort_config = [{"name.keyword": "desc"}, {"id": "asc"}]

        body = {
            "size": 20,
            "query": {
                "bool": {
                    "must": must_query,
                    "filter": filter_query
                }
            },
            "sort": sort_config
        }

        # 🔁 Cursor pagination
        if search_after:
            body["search_after"] = search_after

        res = es.search(index="products", body=body)

        results = []
        last_sort = None

        for hit in res["hits"]["hits"]:
            results.append(hit["_source"])
            last_sort = hit["sort"]

        return Response({
            "results": results,
            "next_cursor": last_sort
        })

class SearchSuggestion(APIView):

    def get(self, request):
        search_query = request.GET.get("search", "").strip()

        if not search_query:
            return Response({"results": []})

        clean_query, filters = extracting_query_params(search_query)

        suggestions = []
        seen = set()

        # ==============================
        # 🔹 1. PRODUCT SUGGESTIONS
        # ==============================
        product_body = {
            "size": 5,
            "_source": ["name","price","img"],
            "query": {
                "bool": {
                    "should": [
                        {
                            "match_phrase_prefix": {
                                "name": {
                                    "query": search_query,
                                    "boost": 3
                                }
                            }
                        },
                        {
                            "multi_match": {
                                "query": search_query,
                                "fields": ["name^2", "brand"],
                                "fuzziness": "AUTO"
                            }
                        }
                    ]
                }
            }
        }

        product_res = es.search(index="products", body=product_body)
        print(product_res)

        for hit in product_res["hits"]["hits"]:
            print(hit)
            name = hit["_source"]["name"]

            price=hit["_source"]["price"]

            img=hit["_source"]["img"][0] if hit["_source"]["img"] else None

            if name not in seen:
                suggestions.append({
                    "type": "product",
                    "value": name,
                    "price": price,
                    "img": img
                })
                seen.add(name)

        # ==============================
        # 🔹 2. STORED QUERY SUGGESTIONS
        # ==============================
        suggestion_body = {
            "size": 5,
            "_source": ["query"],
            "query": {
                "match_phrase_prefix": {
                    "query": clean_query or search_query
                }
            },
            "sort": [
                {"popularity": "desc"}
            ]
        }

        suggestion_res = es.search(index="search_suggestions", body=suggestion_body)

        for hit in suggestion_res["hits"]["hits"]:
            query_text = hit["_source"]["query"]

            if query_text not in seen:
                suggestions.append({
                    "type": "query",
                    "value": query_text
                })
                seen.add(query_text)

        # ==============================
        # 🔹 3. (OPTIONAL) DYNAMIC SUGGESTIONS
        # ==============================
        # only if needed (early typing)
        if len(search_query) <= 5:
            PRICE_BUCKETS = [10000, 20000]

            base_query = clean_query or search_query

            for price in PRICE_BUCKETS:
                text = f"{base_query} under {price}"

                if text not in seen:
                    suggestions.append({
                        "type": "query",
                        "value": text
                    })
                    seen.add(text)

        # ==============================
        # 🔹 FINAL LIMIT
        # ==============================
        suggestions = suggestions[:10]

        return Response({
            "results": suggestions
        })

class ProductDetailView(APIView):

    def get_product(product,variant,color):
        variants_specs = (
            ProductAssignmentSecion.objects
            .select_related("variant", "section")
            .filter(
                product=product,
                variant=variant
            )
            .prefetch_related("section_items")
        )

        quick_specs = (
            ProductSpecification.objects
            .select_related("variant", "spec_type")
            .filter(variant=variant)
        )

        # 4. Fetch images for the selected color
        images_set = ProductImage.objects.filter(
            product=product,
            color=color
        )

        # Fetch the product with the filtered related data
        product = (
            Product.objects
            .select_related("brand", "category")
            .prefetch_related(
                Prefetch(
                    "product_sections",
                    queryset=variants_specs,
                    to_attr="full_specs"
                ),
                Prefetch(
                    "specifications",
                    queryset=quick_specs
                ),
                Prefetch(
                    "images",
                    queryset=images_set
                )
            )
            .get(id=product.id)
        )

       
        product_serializer = ProductSerializer(
            product,
            context={
                "variant": str(variant.id),
                "color_code": str(color.id)
            }
        )

        return product_serializer.data

        

    def get(self,request):
        product_id=request.query_params.get("product_id")
        configuration_id=request.query_params.get("configuration_id")

        variant=request.query_params.get("variant")
        color_code=request.query_params.get("color_code")

        if product_id is None:
            return Response({"error": "Product ID is required"}, status=400)
        if configuration_id is None:
            return Response({"error":"Product Id is required"},status=400)
        Productconfiguration=ProductConfiguration.objects.get(id=configuration_id)

        
        variants_specs=ProductAssignmentSecion.objects.select_related("variant","section").filter(variant=Productconfiguration.variant).prefetch_related("section_items")
        

        available_variants=Product.objects.prefetch_related("ProductConfiguration")


       
        quick_specs=ProductSpecification.objects.select_related("variant","spec_type").filter(variant=Productconfiguration.variant)

        images_set=ProductImage.objects.filter(product=Productconfiguration.product,color=Productconfiguration.color)
 
        product=Product.objects.select_related("brand","category").prefetch_related(Prefetch("product_sections",queryset=variants_specs,to_attr="full_specs"),Prefetch("specifications",queryset=quick_specs),Prefetch("images",queryset=images_set),"ProductConfiguration").get(id=product_id)
        
        product_serializer=ProductSerializer(product,context={
            "variant":variant,"color_code":color_code
        })

        return Response (
            product_serializer.data
            )

    def post(self, request):
        product_id = request.data.get("product_id")
        variant_id = request.data.get("variant_id")
        color_id = request.data.get("color_id")

        print("product_id:", product_id, "variant_id:", variant_id, "color_id:", color_id)

        #  Validate the received IDs
        if not all([product_id, variant_id, color_id]):
            return Response(
                {"error": "Product ID, variant ID and color ID are required"},
                status=400
            )

        #  Find the selected configuration
        try:
            configuration = ProductConfiguration.objects.select_related(
                "product", "variant", "color"
            ).get(
                product_id=product_id,
                variant_id=variant_id,
                color_id=color_id
            )
        except ProductConfiguration.DoesNotExist:
            return Response(
                {"error": "This product configuration is not available"},
                status=404
            )

        product = configuration.product
        variant = configuration.variant
        color = configuration.color

        #  Fetch specifications for the selected variant
        variants_specs = (
            ProductAssignmentSecion.objects
            .select_related("variant", "section")
            .filter(
                product=product,
                variant=variant
            )
            .prefetch_related("section_items")
        )

        quick_specs = (
            ProductSpecification.objects
            .select_related("variant", "spec_type")
            .filter(variant=variant)
        )

        # 4. Fetch images for the selected color
        images_set = ProductImage.objects.filter(
            product=product,
            color=color
        )

        # Fetch the product with the filtered related data
        product = (
            Product.objects
            .select_related("brand", "category")
            .prefetch_related(
                Prefetch(
                    "product_sections",
                    queryset=variants_specs,
                    to_attr="full_specs"
                ),
                Prefetch(
                    "specifications",
                    queryset=quick_specs
                ),
                Prefetch(
                    "images",
                    queryset=images_set
                )
            )
            .get(id=product_id)
        )

       
        product_serializer = ProductSerializer(
            product,
            context={
                "variant": variant,
                "color_code": str(color_id)
            }
        )

        
        return Response({
            **product_serializer.data,
            "configuration_id": configuration.id,
            "variant_id": variant.id,
            "color_id": color.id,
            "price": configuration.price
        })



        

        




class LoginView(APIView):
    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")
        print(email,password)
        user = authenticate(email=email, password=password)
      
        if user is None:
            return Response({"error": "Invalid credentials"}, status=401)

        refresh = RefreshToken.for_user(user)

        response = Response({"message": "Login successful","user":{
            "username":user.username,
            "email":user.email
        }})

        response.set_cookie(
            key="access_token",
            value=str(refresh.access_token),
            httponly=True,
            secure=False,
            samesite="Lax"
        )

        response.set_cookie(
            key="refresh_token",
            value=str(refresh),
            httponly=True,
            secure=False,
            samesite="Lax"
        )

        return response
    


class RefreshView(APIView):
    def post(self, request):
        refresh_token = request.COOKIES.get("refresh_token")

        if not refresh_token:
            raise AuthenticationFailed("No refresh token")

        try:
            refresh = RefreshToken(refresh_token)
            access_token = str(refresh.access_token)
        except:
            raise AuthenticationFailed("Invalid refresh token")

        response = Response({"message": "Token refreshed"})

        response.set_cookie(
            key="access_token",
            value=access_token,
            httponly=True,
            secure=False,
            samesite="Lax"
        )

        return response
    
class LogoutView(APIView):
    def post(self, request):
        response = Response({"message": "Logged out"})

        response.delete_cookie("access_token")
        response.delete_cookie("refresh_token")

        return response

class RegisterView(APIView):
    def post(self, request):
        print(request.data)
        serializer = RegisterSerializer(data=request.data)
        
        if serializer.is_valid():
            user = serializer.save()
            
            # 🔥 Generate tokens immediately
            refresh = RefreshToken.for_user(user)

            response = Response({"message": "user Registered and logged in","user":{
            "username":user.username,
            "email":user.email
        }})

            # 🍪 Set cookies
            response.set_cookie(
                key="access_token",
                value=str(refresh.access_token),
                httponly=True,
                secure=False,
                samesite="Lax"
            )

            response.set_cookie(
                key="refresh_token",
                value=str(refresh),
                httponly=True,
                secure=False,
                samesite="Lax"
            )

            return response
        
       
        return Response({"erro":serializer.errors}, status=400)


class forgot_password(APIView):
    def post(self, request):
        email=request.data.get("email")
        print(email)
        try:
            user=get_user_model().objects.get(email=email)
            #uid
            uid=urlsafe_base64_encode(force_bytes(user.pk))
            #token
            token=PasswordResetTokenGenerator().make_token(user)

            reset_link=f"http://localhost:3001/Reset_Password/{uid}/{token}"
            send_mail(
                subject="Password Reset Request",
                message=f"Click the link to reset your password: {reset_link}",
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[email],
                fail_silently=False,
            )
            print("mail sent")
        except get_user_model().DoesNotExist:
            print("User does not exist")
        
        # logic to send reset password link to the email
        return Response({"message":"Password reset link sent to your email if it exists in our system."})
class ResetPasswordView(APIView):
    def post(self, request,uidb64,token):
        
        new_password = request.data.get("new_password")

        try:
            uid = force_str(urlsafe_base64_decode(uidb64))
            user = get_user_model().objects.get(pk=uid)
            print(uid)
            if not PasswordResetTokenGenerator().check_token(user, token):
                print("invalid ")
                return Response({"error": "Invalid or expired token"}, status=400)

            user.set_password(new_password)
            user.save()

            return Response({"message": "Password reset successful"})
        except (TypeError, ValueError, OverflowError, get_user_model().DoesNotExist):
            print("except")
            return Response({"error": "Invalid token"}, status=400)