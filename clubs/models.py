# Simplified_Activity_System/clubs/models.py
from django.db import models
from django.contrib.auth.models import AbstractUser

USER_ROLES = (
    ('club', '社團申請人'),
    ('reviewer', '審核人員'),
    ('admin', '系統管理員'),
)

class CustomUser(AbstractUser):
    role = models.CharField(max_length=10, choices=USER_ROLES, default='club')
    club_name = models.CharField(max_length=100, blank=True, null=True)

    # 解決 E304 錯誤的關鍵修正，確保系統能啟動
    groups = models.ManyToManyField(
        'auth.Group', related_name='custom_user_groups', blank=True
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission', related_name='custom_user_permissions', blank=True
    )

    def is_reviewer(self):
        return self.role == 'reviewer'