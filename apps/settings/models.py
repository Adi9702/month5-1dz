from django.db import models

# Create your models here.

class Category(models.Model):
    title = models.CharField(max_length=100, verbose_name='Заголовок')

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
    
class Models(models.Model):
    name = models.CharField(max_length=100, verbose_name='Модель')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Модель'
        verbose_name_plural = 'Модели'