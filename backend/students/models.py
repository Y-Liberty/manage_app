from django.db import models
from accounts.models import User


class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student', verbose_name='用户')
    grade = models.CharField(max_length=20, blank=True, verbose_name='年级')
    parent_phone = models.CharField(max_length=20, blank=True, verbose_name='家长电话')
    parent = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, 
                               related_name='children', verbose_name='关联家长')
    total_hours = models.IntegerField(default=0, verbose_name='总课时')
    remaining_hours = models.IntegerField(default=0, verbose_name='剩余课时')
    points = models.IntegerField(default=0, verbose_name='当前积分')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '学生'
        verbose_name_plural = '学生'
    
    def __str__(self):
        return self.user.real_name or self.user.username


class Teacher(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='teacher', verbose_name='用户')
    subject = models.CharField(max_length=50, blank=True, verbose_name='授课科目')
    experience = models.IntegerField(default=0, verbose_name='教学经验(年)')
    avatar = models.ImageField(upload_to='teachers/', blank=True, null=True, verbose_name='头像')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '教师'
        verbose_name_plural = '教师'
    
    def __str__(self):
        return self.user.real_name or self.user.username


class PointRecord(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='point_records', verbose_name='学生')
    change = models.IntegerField(verbose_name='积分变化')
    reason = models.CharField(max_length=200, verbose_name='变动原因')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    
    class Meta:
        verbose_name = '积分记录'
        verbose_name_plural = '积分记录'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.student} - {self.change}积分"
