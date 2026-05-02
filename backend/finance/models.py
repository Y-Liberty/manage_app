from django.db import models
from students.models import Student


class FinanceRecord(models.Model):
    TYPE_CHOICES = [
        ('income', '收入'),
        ('expense', '支出'),
    ]
    
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='income', verbose_name='类型')
    amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='金额')
    description = models.TextField(blank=True, verbose_name='描述')
    student = models.ForeignKey(Student, on_delete=models.SET_NULL, null=True, blank=True, 
                                related_name='finance_records', verbose_name='关联学生')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    
    class Meta:
        verbose_name = '财务记录'
        verbose_name_plural = '财务记录'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.get_type_display()} - ¥{self.amount}"
