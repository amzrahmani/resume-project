from django.db import models


# Create your models here.
class Education(models.Model):
    title = models.CharField(max_length=200,verbose_name='آموزش')
    institute = models.CharField(max_length=200)
    period = models.CharField(max_length=50)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class Experience(models.Model):
    title = models.CharField(max_length=200,verbose_name='تجربه')
    company = models.CharField(max_length=200)
    period = models.CharField(max_length=50)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


# resume/models.py
class Skill(models.Model):
    title = models.CharField(max_length=100, verbose_name='نام مهارت')
    percent = models.PositiveIntegerField(verbose_name='درصد مهارت', default=50)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'مهارت'
        verbose_name_plural = 'مهارت‌ها'

    def __str__(self):
        return self.title
