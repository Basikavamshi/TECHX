from django.db import models
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser, PermissionsMixin
from django.utils import timezone


# ------------------------------------------------
# BASE MODEL (COMMON FIELDS FOR ALL TABLES)
# ------------------------------------------------

class CustomUserManager(BaseUserManager):

    def create_user(self, username, email, password=None):
        if not email:
            raise ValueError("Users must have an email address")
        if not username:
            raise ValueError("Users must have a username")

        email = self.normalize_email(email)
        user = self.model(username=username, email=email)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username, email, password):
        user = self.create_user(username, email, password)
        user.is_staff = True
        user.is_superuser = True
        user.save(using=self._db)
        return user

class User(AbstractBaseUser, PermissionsMixin):
    username = models.CharField(max_length=150, unique=True)

    email = models.EmailField(unique=True)

    is_active = models.BooleanField(default=True)

    is_staff = models.BooleanField(default=False)

    date_joined = models.DateTimeField(default=timezone.now)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'

    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.email





class BaseModel(models.Model):

    id = models.BigAutoField(primary_key=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    is_active = models.BooleanField(default=True)

    deleted_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        abstract = True


# CATEGORY

class Category(BaseModel):

    name = models.CharField(max_length=100)

    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


# BRAND

class Brand(BaseModel):

    name = models.CharField(max_length=150)

    country = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name

# PRODUCT

class Product(BaseModel):

    name = models.CharField(max_length=200)

    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)

    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    price = models.DecimalField(max_digits=10, decimal_places=2)

    release_date = models.DateField(null=True, blank=True)

    description = models.TextField()

    def __str__(self):
        return self.name

#product variants

class ProductVariant(BaseModel):

    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="variants")

    variant_name = models.CharField(max_length=100)

    variant_value = models.CharField(max_length=100)

    attributes=models.JSONField(default=dict, blank=True,null=True)

    def __str__(self):
        return f"{self.category.name} - {self.variant_name}: {self.variant_value}"


    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=[
                    "category",
                    "variant_name",
                    "variant_value"
                ],
                name="unique_category_variant"
            )
        ]
#prodcut colors

class ProductColor(BaseModel):
    product=models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="product_colors",null=True,blank=True
    )

    color_name=models.CharField(max_length=100)

    color_code=models.CharField(max_length=7)  # Hex color code

    def __str__(self):
        return f"{self.product.name} - {self.color_name}"

# ------------------------------------------------
# PRODUCT IMAGES (MULTIPLE IMAGES)
# ------------------------------------------------

class ProductImage(BaseModel):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="images",null=True,blank=True)
    color=models.ForeignKey(ProductColor,on_delete=models.CASCADE,related_name="color_images",null=True,blank=True)
    image = models.ImageField(upload_to="products/",null=True,blank=True)
    image_url=models.URLField(null=True,blank=True)
    def __str__(self):
        return f"{self.image} Image"


# ------------------------------------------------
# SPECIFICATION TYPES
# ------------------------------------------------

class SpecificationType(BaseModel):

    name = models.CharField(max_length=100)

    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.name



# ------------------------------------------------
# PRODUCT SPECIFICATIONS
# ------------------------------------------------

class ProductSpecification(BaseModel):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="specifications"
    )

    variant=models.ForeignKey(ProductVariant, on_delete=models.CASCADE, related_name="specifications",null=True,blank=True)

    spec_type = models.ForeignKey(
        SpecificationType,
        on_delete=models.CASCADE
    )

    value = models.CharField(max_length=200)
    

    def __str__(self):
        return f"{self.product.name} - {self.spec_type.name}"
    
class ProductSpecsSection(BaseModel):

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="specs_category",null=True,blank=True
    )

    title = models.CharField(max_length=200)
    order = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.title}"
    
class ProductAssignmentSecion(BaseModel):
    product=models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="product_sections",null=True,blank=True
    )

    variant=models.ForeignKey(ProductVariant,related_name="product_variant",null=True,blank=True,on_delete=models.CASCADE)

    section = models.ForeignKey(
        ProductSpecsSection,
        on_delete=models.CASCADE,
        related_name="global_section",null=True,blank=True
    )


    order = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.section.title} - {self.product.name} - {self.variant.variant_value if self.variant else 'No Variant'}"

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["product", "section","variant"],
                name="unique_assignment_section_key"
            )
        ]

class ProductSpecsSectionItem(BaseModel):
    
    section = models.ForeignKey(
        ProductAssignmentSecion,
        on_delete=models.CASCADE,
        related_name="section_items"
    )

    key = models.CharField(max_length=200)

    value = models.CharField(max_length=200)

    order = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.key}"

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["section", "key"],
                name="unique_section_key"
            )
        ]


    
#price configuration

class ProductConfiguration(BaseModel):
    product=models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="ProductConfiguration",null=True,blank=True
    )

    variant=models.ForeignKey(ProductVariant,null=True,blank=True,on_delete=models.CASCADE)

    color=models.ForeignKey(ProductColor,null=True,blank=True,on_delete=models.CASCADE)

    price = models.DecimalField(max_digits=10, decimal_places=2)
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["product", "variant","color"],
                name="unique_product_variant_color"
            )
        ]


    

# ------------------------------------------------
# PRODUCT REVIEWS
# ------------------------------------------------

class ProductReview(BaseModel):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="reviews"
    )

    rating = models.FloatField()

    review_text = models.TextField()

    def __str__(self):
        return f"Review - {self.product.name}"


# ------------------------------------------------
# LANGUAGE
# ------------------------------------------------

class Language(BaseModel):

    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


# ------------------------------------------------
# PRODUCT VIDEOS
# ------------------------------------------------

class ProductVideo(BaseModel):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="videos"
    )

    language = models.ForeignKey(
        Language,
        on_delete=models.SET_NULL,
        null=True
    )

    youtube_link = models.URLField()

    channel_name = models.CharField(max_length=200)

    video_title = models.CharField(max_length=200)

    def __str__(self):
        return f"Video - {self.product.name}"


# ------------------------------------------------
# PRODUCT SCORES
# ------------------------------------------------

class ProductScore(BaseModel):

    product = models.OneToOneField(
        Product,
        on_delete=models.CASCADE,
        related_name="score"
    )

    camera = models.FloatField(default=0)

    battery = models.FloatField(default=0)

    performance = models.FloatField(default=0)

    display = models.FloatField(default=0)

    design = models.FloatField(default=0)

    value_for_money = models.FloatField(default=0)

    overall_score = models.FloatField(default=0)

    def save(self, *args, **kwargs):

        scores = [
            self.camera,
            self.battery,
            self.performance,
            self.display,
            self.design,
            self.value_for_money
        ]

        self.overall_score = sum(scores) / len(scores)

        super().save(*args, **kwargs)

    def __str__(self):
        return f"Score - {self.product.name}"


# ------------------------------------------------
# TAGS
# ------------------------------------------------

class Tag(BaseModel):

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class ProductTag(BaseModel):

    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    tag = models.ForeignKey(Tag, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.product.name} - {self.tag.name}"


# ------------------------------------------------
# HIGHLIGHTS (BEST PHONES, TRENDING, ETC.)
# ------------------------------------------------

class Highlight(BaseModel):

    title = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    def __str__(self):
        return self.title


class HighlightProduct(BaseModel):

    highlight = models.ForeignKey(Highlight, on_delete=models.CASCADE)

    product = models.ForeignKey(Product, on_delete=models.CASCADE)


# ------------------------------------------------
# PRODUCT ANALYTICS
# ------------------------------------------------

class ProductAnalytics(BaseModel):

    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    views = models.IntegerField(default=0)

    weekly_views = models.IntegerField(default=0)

    monthly_views = models.IntegerField(default=0)

    clicks = models.IntegerField(default=0)


# ------------------------------------------------
# NEWS
# ------------------------------------------------

class News(BaseModel):

    title = models.CharField(max_length=300)

    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    author = models.CharField(max_length=100)

    content = models.TextField()

    publish_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# ------------------------------------------------
# NEWS IMAGES
# ------------------------------------------------

class NewsImage(BaseModel):

    news = models.ForeignKey(
        News,
        on_delete=models.CASCADE,
        related_name="images"
    )

    image = models.ImageField(upload_to="news/")

    caption = models.CharField(max_length=200, blank=True)


# ------------------------------------------------
# NEWS TAGS
# ------------------------------------------------

class NewsTag(BaseModel):

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class NewsTagMap(BaseModel):

    news = models.ForeignKey(News, on_delete=models.CASCADE)

    tag = models.ForeignKey(NewsTag, on_delete=models.CASCADE)


# ------------------------------------------------
# PRODUCT COMPARISON HISTORY
# ------------------------------------------------

class ComparisonHistory(BaseModel):

    product1 = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="compare_product1"
    )

    product2 = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="compare_product2"
    )

    product3 = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="compare_product3"
    )