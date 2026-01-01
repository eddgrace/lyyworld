mkdir lyy-django
  cd ./lyy-django/
  ls
  django-admin startproject lyyworld
  cd lyyworld
  python manage.py startapp lyyworld
  python manage.py startapp lyyadmin
  python manage.py migrate # 第一次啟動前，要先進行整合，無論你是不是有移轉過來。這也會建立sqlite 的內容。

  python3 ./manage.py runserver
  python3 ./manage.py runserver 0.0.0.0:8000

 ### lyyworld 是建立django 項目管理文件目錄
  (lyy) yepinyu@Mac-mini lyyworld % ls    
__init__.py     asgi.py         settings.py     urls.py         wsgi.py
  
  Asgi 非同步伺服器的網路閘道 與 Wsgi web伺服器網路閘道
  Asgi 基於wsgi 去開發的文件，多了非同步與websocket
  setting.py 是項目配置文件，配置上傳文件目錄
  urls.py 路由配置文件


  ### lyyadmin 是建立web的服務

  (lyy) yepinyu@Mac-mini lyyadmin % ls
__init__.py     admin.py        apps.py         migrations      models.py       tests.py        views.py

models.py 資料庫模型文件--是和資料庫表關聯的
views.py View 邏輯文件，將資料取用至範本去渲染到瀏覽器上。
db.sqlite3 本地端的小型資料庫, 在app裏面
manage.py 項目的管理文件


####掌握資料庫後台建立與分析

![alt text](image/Image001.png)

透過 python3 manage.py createsuperuser

![alt text](image/image002.png)