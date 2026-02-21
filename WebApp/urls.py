from django.urls import path
from WebApp import views
urlpatterns=[
    path("home_page/",views.home_page,name="home_page"),
    path("contact_us/",views.contact_us,name="contact_us"),
    path("all_products/",views.all_products,name="all_products"),
    path("filtered_products/<cat_name>",views.filtered_products,name="filtered_products"),
    path("single_product/<int:pro_id>/",views.single_product,name="single_product"),
    path("signin_signout/",views.signin_signout,name="signin_signout"),
    path("save_user/",views.save_user,name="save_user"),
    path("login_fn/",views.login_fn,name="login_fn"),
    path("logout_fn/",views.logout_fn,name="logout_fn"),
    path("cart/",views.cart,name="cart"),
    path("help/",views.help,name="help"),
    path("about_us/",views.about_us,name="about_us"),
    path("support/",views.support,name="support"),
    path("checkout/",views.checkout,name="checkout"),
    path('cart/',views.cart,name='cart'),
    path('payment/',views.payment,name='payment'),
    path('delete/',views.delete,name='delete'),
    path('save_to_bill/',views.save_to_bill,name='save_to_bill'),
    path('save_to_cart/',views.save_to_cart,name='save_to_cart'),

    ]
