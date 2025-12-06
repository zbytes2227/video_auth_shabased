from django.db import models
from django.contrib.auth.models import User

class Video(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    file = models.FileField(upload_to='videos/')
    sha256 = models.CharField(max_length=64)
    status = models.CharField(max_length=10)  # 'Duplicate' or 'Verified'
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.file.name
