import json

from backend_app.models import (
    Product,
    Brand,
    Category,
    ProductImage,
    ProductSpecification,
    SpecificationType
)


# --------------------------------------------
# LOAD JSON FILE
# --------------------------------------------

with open(r"E:\Btech_Projects\techxnew\webscraping\mobile_data.json","r") as json_data:
     data=json.loads(json_data.read())['data']


# --------------------------------------------
# CREATE CATEGORY
# --------------------------------------------

category, created = Category.objects.get_or_create(
    name="Smartphones",
    defaults={
        "description": "Mobile Phones"
    }
)

print("Category Ready")


# --------------------------------------------
# LOOP PRODUCTS
# --------------------------------------------

for item in data:

    # ----------------------------------------
    # BRAND
    # ----------------------------------------

    brand_name = item["title"].split()[0]

    brand, created = Brand.objects.get_or_create(
        name=brand_name
    )

    # ----------------------------------------
    # CLEAN PRICE
    # ----------------------------------------

    price = (
        item["price"]
        .replace("₹", "")
        .replace(",", "")
    )

    # ----------------------------------------
    # PRODUCT
    # ----------------------------------------

    product = Product.objects.create(
        name=item["title"],
        brand=brand,
        category=category,
        price=float(price),
        description=item["title"]
    )

    print(f"Created Product: {product.name}")

    # ----------------------------------------
    # PRODUCT IMAGE
    # ----------------------------------------

    ProductImage.objects.create(
        product=product,
        image_url=item["image"]
    )



print("All Products Imported Successfully!")