from django.db import models
from datetime import datetime
# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=150, verbose_name='Nombre')

    class Meta:
        db_table = 'category'
        verbose_name_plural = 'categorías'
        verbose_name = 'categoría'
        ordering = ['id']
    def __str__(self):
        return self.name
class Depto(models.Model):
    name = models.CharField(max_length=150, verbose_name='Nombre')
    class Meta:
        db_table = 'depto'
        verbose_name_plural = 'departementos'
        verbose_name = 'departamento'
        ordering = ['id']
    def __str__(self):
        return self.name

class Person(models.Model):
    depto    = models.ManyToManyField(Depto)
    category  = models.ForeignKey(Category,on_delete=models.CASCADE)
    names = models.CharField(max_length=150, verbose_name= 'Nombres')
    dni   = models.CharField(max_length=10, unique=True, verbose_name='Cédula')
    age   = models.PositiveIntegerField(default=0, verbose_name= 'Edad')
    salary= models.DecimalField(default=0, max_digits=9, decimal_places=2, verbose_name= 'Salario')
    created = models.DateTimeField(auto_now=True, verbose_name='Fecha de Creación')
    updated = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de Creación')
    avatar  = models.ImageField(upload_to='avatar',null=True, blank=True, verbose_name='Imagen')
    cvitae  = models.FileField(upload_to='cvitae',null=True, blank=True, verbose_name='Curriculum Vitae')

    class Meta:
        db_table = 'person'
        verbose_name_plural = 'personas'
        verbose_name = 'persona'
        ordering = ['id']
    def __str__(self):
        return self.names


