import logging
from logging.handlers import RotatingFileHandler

# Logga nomlash
logger = logging.getLogger('log_rotation_example')
logger.setLevel(logging.INFO)

# Logga chiqish formatini belgilash
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

# Logni qayta tiklash uchun handler yaratish
handler = RotatingFileHandler('log_rotation_example.log', maxBytes=1024*1024*10, backupCount=5)
handler.setFormatter(formatter)

# Logga chiqishni qo'shish
logger.addHandler(handler)

# Logga yozish
logger.info('Logga yozish boshlandi')
logger.warning('Logga yozish davom etmoqda')
logger.error('Logga yozish muvaffaqiyatli tugadi')
```

Kodni ishga tushirish uchun quyidagilarni amalga oshiring:

1. Kodni `python` ni yordamida ishga tushiring.
2. Log fayli `log_rotation_example.log` yaratilishi kerak. Agar log fayli mavjud bo'lsa, uni o'chirib tashlang.
3. Kodni ishga tushirgandan so'ng, log faylini ochib ko'ring. Ushbu kod logni qayta tiklash uchun mo'ljallangan bo'lib, log faylini 10 MB gacha qayta tiklaydi va 5 ta eski log faylini saqlaydi.
