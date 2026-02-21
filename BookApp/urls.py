from django.urls import path
from BookApp import views

urlpatterns = [
    path('dashboard/',views.dashboard,name="dashboard"),
    path('add_category/',views.add_category,name="add_category"),
    path("save_category/",views.save_category,name="save_category"),
    path("display_categories/",views.display_categories,name="display_categories"),
    path("edit_category/<int:category_id>/",views.edit_category,name="edit_category"),
    path("update_category/<int:category_id>/",views.update_category,name="update_category"),
    path("delete_category/<int:category_id>/",views.delete_category,name="delete_category"),
    path("add_product/",views.add_product,name="add_product"),
    path("display_products/",views.display_products,name="display_products"),
    path("save_product/",views.save_product,name="save_product"),
    path("edit_product/<int:product_id>",views.edit_product,name="edit_product"),
    path("update_product/<int:product_id>",views.update_product,name="update_product"),
    path("delete_product/<int:product_id>",views.delete_product,name="delete_product"),
    path("",views.login_page,name="login_page"),
    path("admin_login_fn/",views.admin_login_fn,name="admin_login_fn"),
    path("logout_fn/",views.logout_fn,name="logout_fn"),
    
    
    ]
