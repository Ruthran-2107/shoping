from django.urls import path
from .import views

urlpatterns = [

    path('',views.home,name="home"),
    path('signup',views.signup,name="signup"),
    path('login',views.login_page,name="login"),
    path('logout',views.logout_page,name="logout"),
    path('collection',views.collection,name="collection"),
    path('cart',views.cart_page,name="cart"),
    path('fav_page',views.fav_page,name="fav_page"),
    path('fav_view',views.fav_view,name="fav_view"),
    path('fav',views.fav_page,name="fav_page"),
    path('remove_fav/<str:fid>',views.remove_fav,name="remove_fav"),
    path('remove_cart/<str:cid>',views.remove_cart,name="remove_cart"),
    path('collection/<str:name>',views.collectionView,name="collection"),
    path('collection/<str:cname>/<str:pname>',views.product_details,name="product_details"),
    path('addtocart',views.add_to_cart,name="addtocart"),
]