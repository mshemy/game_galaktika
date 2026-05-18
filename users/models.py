from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
   photo = models.ImageField(upload_to="users/%Y/%m/%d/", blank=True, null=True, verbose_name="Фотография")
   date_birth = models.DateTimeField(blank=True, null=True, verbose_name="Дата рождения")

   groups = models.ManyToManyField(
       'auth.Group',
       related_name='users_user_groups',
       blank=True,
       verbose_name='groups',
       help_text='The groups this user belongs to.'
   )
   user_permissions = models.ManyToManyField(
       'auth.Permission',
       related_name='users_user_permissions',
       blank=True,
       verbose_name='user permissions',
       help_text='Specific permissions for this user.'
   )