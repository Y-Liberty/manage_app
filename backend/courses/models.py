from django.db import models
from students.models import Student, Teacher


class Course(models.Model):
    STATUS_CHOICES = [
        ('active', '进行中'),
        ('inactive', '已结束'),
    ]
    
    name = models.CharField(max_length=100, verbose_name='课程名称')
    description = models.TextField(blank=True, verbose_name='课程描述')
    subject = models.CharField(max_length=50, blank=True, verbose_name='科目')
    duration = models.IntegerField(default=60, verbose_name='课时长度(分钟)')
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name='课程价格')
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, 
                                related_name='courses', verbose_name='授课教师')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active', verbose_name='状态')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '课程'
        verbose_name_plural = '课程'
    
    def __str__(self):
        return self.name


class CourseEnrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments', verbose_name='学生')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments', verbose_name='课程')
    enrolled_at = models.DateTimeField(auto_now_add=True, verbose_name='选课时间')
    completed_hours = models.IntegerField(default=0, verbose_name='已完成课时')
    
    class Meta:
        verbose_name = '选课记录'
        verbose_name_plural = '选课记录'
        unique_together = ['student', 'course']
    
    def __str__(self):
        return f"{self.student} - {self.course}"


class Attendance(models.Model):
    STATUS_CHOICES = [
        ('present', '到课'),
        ('absent', '缺勤'),
        ('late', '迟到'),
    ]
    
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='attendances', verbose_name='课程')
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendances', verbose_name='学生')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='present', verbose_name='状态')
    sign_in_time = models.DateTimeField(auto_now_add=True, verbose_name='签到时间')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    
    class Meta:
        verbose_name = '签到记录'
        verbose_name_plural = '签到记录'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.student} - {self.course} - {self.status}"


class Homework(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='homeworks', verbose_name='课程')
    title = models.CharField(max_length=100, verbose_name='作业标题')
    content = models.TextField(verbose_name='作业内容')
    deadline = models.DateTimeField(null=True, blank=True, verbose_name='截止时间')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    
    class Meta:
        verbose_name = '作业'
        verbose_name_plural = '作业'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title


class HomeworkSubmission(models.Model):
    homework = models.ForeignKey(Homework, on_delete=models.CASCADE, related_name='submissions', verbose_name='作业')
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='submissions', verbose_name='学生')
    content = models.TextField(verbose_name='提交内容')
    score = models.IntegerField(null=True, blank=True, verbose_name='评分')
    comment = models.TextField(blank=True, verbose_name='评语')
    submitted_at = models.DateTimeField(auto_now_add=True, verbose_name='提交时间')
    graded_at = models.DateTimeField(null=True, blank=True, verbose_name='批改时间')
    
    class Meta:
        verbose_name = '作业提交'
        verbose_name_plural = '作业提交'
        unique_together = ['homework', 'student']
    
    def __str__(self):
        return f"{self.student} - {self.homework}"
