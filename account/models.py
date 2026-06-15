from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    user_type_choices = [
        ('customer', 'customer'),
        ('seller', 'seller'),
    ]
    user_type = models.CharField(max_length=100, choices=user_type_choices, default='customer')


# **============================**
# **================================**
#الاول: الحسابات (Accounts)
# كمستخدم جديد
# أريد إنشاء حساب بسهولة باستخدام:
# رقم الهاتف
# أو
# البريد الإلكتروني
# حتى أتمكن من استخدام التطبيق.
#
# كصاحب خدمة
# أريد إنشاء صفحة خاصة بخدمتي تحتوي على:
# اسم النشاط
# الصور
# الموقع
# أوقات العمل
# وصف الخدمة
# حتى يتمكن العملاء من الوصول إليّ.






