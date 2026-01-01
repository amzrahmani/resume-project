from django.db import models


# Create your models here.
class ContactUsProject(models.Model):
    full_name = models.CharField(verbose_name='نام نام خانوادگی', max_length=300)
    email = models.EmailField(verbose_name='ایمیل', max_length=300)
    messages = models.TextField(verbose_name='متن پیام')
    created = models.DateTimeField(verbose_name='تاریخ ایجاد', auto_now_add=True)
    response = models.TextField(verbose_name='پاسخ تماس باما', null=True, blank=True)
    is_read_by_admin = models.BooleanField(verbose_name='خوانده شده توسط ادمین', default=False)

    class Meta:
        verbose_name = 'فرم تماس با ما'
        verbose_name_plural = 'لیست تماس باما'

    def __str__(self):
        return self.full_name


class ProfileUser(models.Model):
    image = models.ImageField(upload_to=' images')
