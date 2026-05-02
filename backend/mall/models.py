from django.db import models
from students.models import Student


class Product(models.Model):
    STATUS_CHOICES = [
        ('active', '上架'),
        ('inactive', '下架'),
    ]
    
    name = models.CharField(max_length=100, verbose_name='商品名称')
    description = models.TextField(blank=True, verbose_name='商品描述')
    points_required = models.IntegerField(verbose_name='所需积分')
    stock = models.IntegerField(default=0, verbose_name='库存数量')
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name='商品图片')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active', verbose_name='状态')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '商品'
        verbose_name_plural = '商品'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name


class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', '待处理'),
        ('shipped', '已发货'),
        ('completed', '已完成'),
        ('canceled', '已取消'),
    ]
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='orders', verbose_name='学生')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='orders', verbose_name='商品')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name='状态')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    shipped_at = models.DateTimeField(null=True, blank=True, verbose_name='发货时间')
    
    class Meta:
        verbose_name = '兑换订单'
        verbose_name_plural = '兑换订单'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.student} - {self.product}"
