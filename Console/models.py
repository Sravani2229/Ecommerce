from django.db import models


class Category_product_type(models.Model):
    product_type = models.CharField(max_length=50)

    def __str__(self):
        return self.product_type


class Sub_Category_product_name(models.Model):
    category_product_type = models.ForeignKey(
        Category_product_type,
        on_delete=models.CASCADE,
        related_name='product_subcategories'
    )
    product_name = models.CharField(max_length=100)

    def __str__(self):
        return self.product_name


class Internal_brand(models.Model):
    category_product_type = models.ForeignKey(
        Category_product_type,
        on_delete=models.CASCADE,
        related_name='product_brands'
    )
    sub_category_product_name = models.ForeignKey(
        Sub_Category_product_name,
        on_delete=models.CASCADE,
        related_name='subcategory_brands'
    )
    brand = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.brand if self.brand else "No Brand"


class Category_tax_type(models.Model):
    tax_type = models.CharField(max_length=50)

    def __str__(self):
        return self.tax_type


class Sub_Category_tax_category(models.Model):
    category_tax_type = models.ForeignKey(
        Category_tax_type,
        on_delete=models.CASCADE,
        related_name='tax_subcategories'
    )
    tax_category = models.CharField(max_length=50)

    def __str__(self):
        return self.tax_category


class Internal_tax_percentage(models.Model):
    category_tax_type = models.ForeignKey(
        Category_tax_type,
        on_delete=models.CASCADE,
        related_name='tax_percentages'
    )
    sub_category_tax_category = models.ForeignKey(
        Sub_Category_tax_category,
        on_delete=models.CASCADE,
        related_name='subcategory_tax_percentages'
    )
    tax_percentage = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return str(self.tax_percentage) if self.tax_percentage else "0.00"


class Category_discount_type(models.Model):
    discount_type = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return self.discount_type if self.discount_type else "No Discount"


class Sub_Category_discount_value(models.Model):
    category_discount_type = models.ForeignKey(
        Category_discount_type,
        on_delete=models.CASCADE,
        related_name='discount_subcategories'
    )
    # selling_price = models.DecimalField(max_digits=8, decimal_places=2)
    discount_value = models.DecimalField(max_digits=8, decimal_places=2, default=0)

    def __str__(self):
        return str(self.discount_value)


class Products(models.Model):
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    product_short_description = models.CharField(max_length=200)
    model_number = models.CharField(max_length=50, blank=True, null=True)
    sku = models.CharField(max_length=100, unique=True, default='0')
    barcode = models.CharField(max_length=100, blank=True, null=True)
    barcode_image = models.ImageField(upload_to='barcodes/', blank=True, null=True)

    base_price = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    # discount_value = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    selling_price = models.DecimalField(max_digits=8, decimal_places=2)
    final_price = models.DecimalField(max_digits=8, decimal_places=2,null=True, blank=True)
    cost_price = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True, default=0)
    profit_margin = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)

    category_product_type = models.ForeignKey(Category_product_type, on_delete=models.CASCADE, null=True, blank=True)
    sub_category_product_name = models.ForeignKey(Sub_Category_product_name, on_delete=models.CASCADE, null=True, blank=True)
    internal_brand = models.ForeignKey(Internal_brand, on_delete=models.CASCADE, null=True, blank=True)

    category_tax_type = models.ForeignKey(Category_tax_type, on_delete=models.CASCADE, null=True, blank=True)
    sub_category_tax_category = models.ForeignKey(Sub_Category_tax_category, on_delete=models.CASCADE, null=True, blank=True)
    internal_tax_percentage = models.ForeignKey(Internal_tax_percentage, on_delete=models.CASCADE, null=True, blank=True)

    category_discount_type = models.ForeignKey(Category_discount_type, on_delete=models.CASCADE, null=True, blank=True)
    sub_category_discount_value = models.ForeignKey(Sub_Category_discount_value, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.sub_category_product_name.product_name if self.sub_category_product_name else "Unnamed Product"