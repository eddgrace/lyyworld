from django.shortcuts import render, HttpResponse

import json
from django.http import JsonResponse

def index(request):
    eddie=request.GET['eddie']
    return HttpResponse("Hello, <a href='http://www.yahoo.com.tw'>" + eddie + "</a>")   

def getNews(request):
    news = [
        {"title": "那裏的人為什麼這麼帥", "date": "2026-01-04 21:07:00"},
        {"title": "委內納拉總統被抓", "date": "2026-01-04 21:07:00"},
    ]
    #return HttpResponse(json.dumps(news), content_type="application/json")
    return JsonResponse(news,safe=False)
#首頁
def myhome(request):
    return render(request, "templates/index.html")