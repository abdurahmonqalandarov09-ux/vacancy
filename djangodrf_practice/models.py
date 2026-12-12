from django.db import models
from django.contrib.auth.models import User



class Category(models.Model):
    category_name = models.CharField(max_length=120)


    def __str__(self):
        return self.category_name



class Vacancy(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='vacancies')
    title = models.CharField(max_length=120)
    caption = models.TextField()
    category_id = models.ForeignKey(Category, on_delete=models.CASCADE)
    salary = models.PositiveIntegerField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.title



# class Users(models.Model):
#     username = models.CharField(max_length=120)
#     age = models.PositiveIntegerField()
#     phone = models.CharField(max_length=13)
#     about = models.TextField(blank=True)
#     is_active = models.BooleanField(default=True)
#     created_at = models.DateTimeField(auto_now_add=True)



#     def __str__(self):
#         return self.username




class Request(models.Model):
    STATUS = [
        ('pending', 'В обработке'),
        ('accepted', 'Принято'),
        ('rejected', 'Отказано')
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    vacancy = models.ForeignKey(Vacancy, on_delete=models.CASCADE)
    description = models.TextField()
    status = models.CharField(max_length=120, choices=STATUS, default='pending')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)



    