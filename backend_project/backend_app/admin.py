
from django.contrib import admin
from .models import *
from django.contrib.auth.admin import UserAdmin
from .models import User


# ------------------------------------------------
# PRODUCT RELATED INLINES
# ------------------------------------------------
class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


class ProductSpecificationInline(admin.TabularInline):
    model = ProductSpecification
    extra = 1



class ProductVideoInline(admin.TabularInline):
    model = ProductVideo
    extra = 1


class ProductVariantInline(admin.TabularInline):
    model = ProductVariant
    extra = 1


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ('username', 'email', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active')
    fieldsets = (
        (None, {'fields': ('username', 'email', 'password')}),
        ('Permissions', {'fields': ('is_staff', 'is_active')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2', 'is_staff', 'is_active')}
         ),
    )
    search_fields = ('email',)
    ordering = ('email',)

# ------------------------------------------------
# PRODUCT ADMIN
# ------------------------------------------------


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "brand",
        "category",
        "price",
        "is_active",
        "created_at"
    )

    list_filter = (
        "brand",
        "category",
        "is_active"
    )

    search_fields = ("name",)

    inlines = [
        ProductImageInline,
        ProductSpecificationInline,
        ProductVideoInline
    ]


# ------------------------------------------------
# CATEGORY ADMIN
# ------------------------------------------------

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = ("name", "created_at")

    search_fields = ("name",)


# ------------------------------------------------
# BRAND ADMIN
# ------------------------------------------------

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):

    list_display = ("name", "country", "created_at")

    search_fields = ("name",)


# ------------------------------------------------
# SPECIFICATION TYPE ADMIN
# ------------------------------------------------

@admin.register(SpecificationType)
class SpecificationTypeAdmin(admin.ModelAdmin):

    list_display = ("name", "category")

    list_filter = ("category",)


# ------------------------------------------------
# PRODUCT SCORE ADMIN
# ------------------------------------------------

@admin.register(ProductScore)
class ProductScoreAdmin(admin.ModelAdmin):

    list_display = (
        "product",
        "camera",
        "battery",
        "performance",
        "display",
        "overall_score"
    )


# ------------------------------------------------
# TAG ADMIN
# ------------------------------------------------

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):

    list_display = ("name",)

    search_fields = ("name",)


@admin.register(ProductTag)
class ProductTagAdmin(admin.ModelAdmin):

    list_display = ("product", "tag")

    list_filter = ("tag",)


# ------------------------------------------------
# HIGHLIGHT ADMIN
# ------------------------------------------------

@admin.register(Highlight)
class HighlightAdmin(admin.ModelAdmin):

    list_display = ("title",)


@admin.register(HighlightProduct)
class HighlightProductAdmin(admin.ModelAdmin):

    list_display = ("highlight", "product")


# ------------------------------------------------
# PRODUCT ANALYTICS ADMIN
# ------------------------------------------------

@admin.register(ProductAnalytics)
class ProductAnalyticsAdmin(admin.ModelAdmin):

    list_display = (
        "product",
        "views",
        "weekly_views",
        "monthly_views",
        "clicks"
    )


# ------------------------------------------------
# LANGUAGE ADMIN
# ------------------------------------------------

@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):

    list_display = ("name",)


# ------------------------------------------------
# NEWS RELATED INLINES
# ------------------------------------------------

class NewsImageInline(admin.TabularInline):
    model = NewsImage
    extra = 1


# ------------------------------------------------
# NEWS ADMIN
# ------------------------------------------------

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "category",
        "author",
        "publish_date"
    )

    list_filter = ("category",)

    search_fields = ("title",)

    inlines = [NewsImageInline]


# ------------------------------------------------
# NEWS TAG ADMIN
# ------------------------------------------------

@admin.register(NewsTag)
class NewsTagAdmin(admin.ModelAdmin):

    list_display = ("name",)


@admin.register(NewsTagMap)
class NewsTagMapAdmin(admin.ModelAdmin):

    list_display = ("news", "tag")


# ------------------------------------------------
# PRODUCT COMPARISON ADMIN
# ------------------------------------------------

@admin.register(ComparisonHistory)
class ComparisonHistoryAdmin(admin.ModelAdmin):

    list_display = (
        "product1",
        "product2",
        "product3",
        "created_at"
    )
@admin.register(ProductAssignmentSecion)
class ProductAssignmentSecion(admin.ModelAdmin):

    list_display=(
        "product",
        "section",
        "order"
    )

@admin.register(ProductSpecsSection)
class ProductSpecsSectionAdmin(admin.ModelAdmin):

    list_display = (
        "category",
        "title",
        "order"
    )

    list_filter = ("category",)

@admin.register(ProductSpecsSectionItem)
class ProductSpecsSectionItemAdmin(admin.ModelAdmin):
    list_display = (
        "section",
        "key",
        "value"
    )

    list_filter = ("section",)

@admin.register(ProductVariant)
class ProductVariantAdmin(admin.ModelAdmin):
    list_display = (
        "category",
        "variant_name",
        "variant_value"
    )

    list_filter = ("category",)

@admin.register(ProductColor)
class ProductColorAdmin(admin.ModelAdmin):
    list_display = (
        "color_name",
        "color_code"
    )
    list_filter = ("color_name",)

@admin.register(ProductConfiguration)
class ProductConfiguration(admin.ModelAdmin):
    list_display = (
        "product",
        "variant",
        "color",
        "price"
    )

    list_filter = ("variant",)
