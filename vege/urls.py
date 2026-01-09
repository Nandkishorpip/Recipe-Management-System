from django.urls import path
from .views import recipes, delete_recipe, update_recipe, login_page,register_page, logout_page

urlpatterns = [
    # path('admin/', admin.site.urls),
	# path('',include('vege.urls')),
	path('recipes/',recipes, name="recipes"),
	path('delete_recipe/<id>/', delete_recipe, name='delete_recipe'),
	path('update_recipe/<id>/', update_recipe ,name='update_recipe'),
	path('login/',login_page,name='login_page'),
	path('register/',register_page,name='register_page'),
	path('logout/',logout_page,name='logout_page')
]
