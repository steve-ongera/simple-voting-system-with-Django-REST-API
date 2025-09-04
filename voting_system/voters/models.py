from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin

class VoterManager(BaseUserManager):
    def create_user(self, username, password, role='voter'):
        user = self.model(username=username, role=role)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username, password):
        user = self.create_user(username, password, role='admin')
        user.is_admin = True
        user.save(using=self._db)
        return user


class Voter(AbstractBaseUser, PermissionsMixin):
    username = models.CharField(max_length=100, unique=True)   # First name in ID
    role = models.CharField(
        max_length=10,
        choices=[('admin', 'Admin'), ('voter', 'Voter')],
        default='voter'
    )
    has_voted = models.BooleanField(default=False)

    # Required for Django Admin
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)   # Must exist for admin site access
    is_superuser = models.BooleanField(default=False)

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = []

    objects = VoterManager()

    def __str__(self):
        return self.username

    # Permissions (so admin works properly)
    def has_perm(self, perm, obj=None):
        return self.is_superuser

    def has_module_perms(self, app_label):
        return True


class Vote(models.Model):
    voter = models.OneToOneField(Voter, on_delete=models.CASCADE)  # one vote per voter
    candidate = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.voter.username} voted {self.candidate}"
