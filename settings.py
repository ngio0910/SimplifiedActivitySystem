# Simplified_Activity_System/settings.py
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

SECRET_KEY = 'a-simple-secret-key-for-now'
DEBUG = True
ALLOWED_HOSTS = ['*'] # 允許任何連線

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'clubs', # 您的應用程式
]

# ... (省略中間的標準設定) ...

TEMPLATES = [
    {
        # ...
        'DIRS': [BASE_DIR / 'templates'], # 模板設定
        # ...
    },
]

# ... (省略中間的標準設定) ...

# 核心設定
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# ... (省略中間的標準設定) ...

# 客製化 User Model (假設您已成功修改 clubs/models.py)
AUTH_USER_MODEL = 'clubs.CustomUser'
LOGIN_REDIRECT_URL = '/dashboard/'
LOGIN_URL = '/accounts/login/'