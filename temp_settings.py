# temp_settings.py
from kodgalaktiki.settings import *

# Отключаем кастомную модель для работы со старым бэкапом
# AUTH_USER_MODEL = 'users.User'

# Указываем путь к вашему старому бэкапу
DATABASES['default']['NAME'] = BASE_DIR / 'backup_db' / 'db_2026-05-18_03-03.sqlite3'  # ← укажите точное имя файла