from django.db import models

# Create your models here.

from django.db import models


class Project(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان پروژه")
    description = models.TextField(verbose_name="توضیح کوتاه")
    image = models.ImageField(upload_to='projects/', verbose_name="عکس پروژه")
    date = models.DateField(verbose_name="تاریخ")
    github_url = models.URLField(blank=True, null=True, verbose_name="لینک گیت")
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-date']
        verbose_name = "نمونه‌کار"
        verbose_name_plural = "نمونه‌کارها"

    def __str__(self):
        return self.title
