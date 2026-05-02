from rest_framework import serializers
from accounts.models import User
from students.models import Student, Teacher, PointRecord
from courses.models import Course, CourseEnrollment, Attendance, Homework, HomeworkSubmission
from finance.models import FinanceRecord
from mall.models import Product, Order


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role', 'real_name', 'phone', 'is_active', 'created_at']
        read_only_fields = ['created_at']


class TeacherSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Teacher
        fields = ['id', 'user', 'subject', 'experience', 'created_at']


class StudentSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Student
        fields = ['id', 'user', 'grade', 'parent_phone', 'total_hours', 'remaining_hours', 'points', 'created_at']


class CourseSerializer(serializers.ModelSerializer):
    teacher = TeacherSerializer(read_only=True)
    
    class Meta:
        model = Course
        fields = ['id', 'name', 'description', 'subject', 'duration', 'price', 'teacher', 'status', 'created_at']


class CourseEnrollmentSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)
    course = CourseSerializer(read_only=True)
    
    class Meta:
        model = CourseEnrollment
        fields = ['id', 'student', 'course', 'enrolled_at', 'completed_hours']


class AttendanceSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)
    course = CourseSerializer(read_only=True)
    
    class Meta:
        model = Attendance
        fields = ['id', 'student', 'course', 'status', 'sign_in_time', 'created_at']


class HomeworkSerializer(serializers.ModelSerializer):
    course = CourseSerializer(read_only=True)
    
    class Meta:
        model = Homework
        fields = ['id', 'course', 'title', 'content', 'deadline', 'created_at']


class HomeworkSubmissionSerializer(serializers.ModelSerializer):
    homework = HomeworkSerializer(read_only=True)
    student = StudentSerializer(read_only=True)
    
    class Meta:
        model = HomeworkSubmission
        fields = ['id', 'homework', 'student', 'content', 'score', 'comment', 'submitted_at', 'graded_at']


class FinanceRecordSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)
    
    class Meta:
        model = FinanceRecord
        fields = ['id', 'type', 'amount', 'description', 'student', 'created_at']


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'points_required', 'stock', 'image', 'status', 'created_at']


class OrderSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)
    product = ProductSerializer(read_only=True)
    
    class Meta:
        model = Order
        fields = ['id', 'student', 'product', 'status', 'created_at', 'shipped_at']


class PointRecordSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)
    
    class Meta:
        model = PointRecord
        fields = ['id', 'student', 'change', 'reason', 'created_at']
