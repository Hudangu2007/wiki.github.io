from django.urls import path

from . import views
app_name = "encyclopedia"
urlpatterns = [
    path("", views.index, name="index"),
    path("search/", views.search, name="search"), #Bắt buộc đặt trước entry ko bị hiểu nhầm là tên entry
    path("random/",views.random_page,name = "random"),
    path("create/", views.create, name = "create"),
    path("<str:entry>", views.entries, name ="entry")    
]  
