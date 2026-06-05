from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Branch(models.Model):
    name = models.CharField(verbose_name='Название', max_length=200)
    address = models.CharField(verbose_name='Адрес', max_length=200)
     
     
     
    class Meta:
        verbose_name = 'Филиал'
        verbose_name_plural = 'Филиалы'
        ordering = ['name'] 
        
    
    def __str__(self):
        return self.name


class Process(models.Model):
    name = models.CharField(verbose_name='Название', max_length=200)
    branch = models.ForeignKey(Branch, related_name='processes', verbose_name='Филиал', on_delete=models.CASCADE)
    
    
    class Meta:
        verbose_name = 'Процесс'
        verbose_name_plural = 'Процессы'
        ordering = ['name']
        
    def __str__(self):
        return self.name


class Deal(models.Model):
    title = models.CharField(verbose_name='Название сделки', max_length=100)
    amount = models.DecimalField(verbose_name='Сумма', max_digits=20, decimal_places=2)
    created_at = models.DateField(verbose_name='Дата создания', auto_now_add=True)
    process = models.ForeignKey(Process, related_name='deals', verbose_name='Процесс', on_delete=models.CASCADE)
    client = models.ForeignKey(User, related_name='deals', verbose_name='Клиент', on_delete=models.CASCADE)


    
    class Meta:
        verbose_name = 'Сделка'
        verbose_name_plural = 'Сделки'
        ordering = ['-created_at']
        
        
    def __str__(self):
        return self.title