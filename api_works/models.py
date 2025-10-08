from django.db import models

from django.contrib.auth.models import User


class Task_Models(models.Model):

    task_name=models.CharField(max_length=50)

    description=models.TextField(max_length=150)

    create_at=models.DateField(auto_now_add=True)

    due_date=models.DateField(null=True,blank=True)

    user_id=models.ForeignKey(User,on_delete=models.CASCADE)

    def __str__(self):
        return self.task_name