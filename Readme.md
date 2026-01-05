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



# 掌握簡單網頁路由
Dijango 框架的路由：其實就是用戶讀取網頁時候的url 網址有關的路徑，會跳轉到不同的網頁。
這個路由是由框架中的url.py 文件決定

path('admin',admin.site.urls),
Path (網頁路徑的字串，這個路徑對應的網頁)
注意：這個路徑對應的網頁實質上就是一個Python 函數。

# 掌握自定議網頁的函數
網頁上面用戶可以訪問的網頁呈現什麼功能，都是卸載views.py的這個文件
理解views 就是Django 框架中的視圖(網頁上面可以看到的內容)。

### views.py
from django.shortcuts import render, HttpResponse

### url.py
import lyyadmin.views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lyyadmin.views.index),
]


## 框架文件作用

__init__.py 的作用：在文件夾內預設存在，創建項目和應用的時候便會建立。
主要作用：為了給其它文件引用前，預先載入的值(預處理)

Migration 目錄: 是models.py 定義類以後，會生成一些資料庫Table 操作的指令。這是一個臨時的目錄 只有在migrate 執行後才會真正被使用。

Setting.py 是針對整個應用程式的設定，包括資料庫連線、資源、語系、時區等。

# 理解http接口
api : 應用程式的接口。
http 主要用於網頁上的傳輸協議
使用http 接口，就相當於使用網址的型式。
前端開發者：運用HTTP網址來取得資料，利用http服務來傳送資料，以獲取指定的資料或改變伺服器上的一些資料。
http://網址?參數1=值&參數2=值…
通過url網址的型式可以傳遞多個參數，每個參數之間使用&符號隔開

# Python 程式json 格式化
方法一：使用python 的json 函數，使用HttpResponse 輸出json 字串。
方法二：使用django 框架中的JsonResponse 直接可以傳回json 資料
Json 資料：簡單去理解一下如下：類似 Python
Json 對象：類似python 中的字典{鍵1: 值1，鍵2: 值2}
Json 數列：類似python 中的列表[值1，值2，值3…]，這些值可公是某個對象，釓可以是列表

被序列化(將資料類型的變量轉為json格式的結果)，以後\u90a3\是unicode 碼
前端開發人員拿到json 字串以後，進行反序列化即可把資料使用正確的中文型式

# 配置模板頁的路徑
(1)建立模板目錄夾template, 存放html 模版
建立lyy首頁index.html
(2)配置模版目錄夾
打開settings.py , 找到 template變數，找到鍵為"DIRS", 設定值為BASE

