from django.db import models
from account.models import User

class Category(models.Model):
    name = models.CharField(max_length=200)


    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural = 'categories'


class Service(models.Model):
    seller = models.ForeignKey(User,on_delete=models.CASCADE,related_name='services')
    category = models.ForeignKey(Category, related_name='services', on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    price = models.FloatField()
    image = models.ImageField(upload_to='photos/%y/%m/%d')
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural = 'services'




# Create your models here.

# **============================**
# **================================**


#  التاني : الخدمات (Services)
# كمستهلك
# أريد تصفح الخدمات حسب القسم والمنطقة
# حتى أصل للخدمة المناسبة بسرعة.
#
# كمستهلك
# أريد البحث عن خدمة أو محل
# حتى أتمكن من العثور على ما أحتاجه بسهولة.
#
# كصاحب خدمة
# أريد إضافة منتجات أو خدمات داخل صفحتي
# حتى يستطيع العملاء طلبها.
#
