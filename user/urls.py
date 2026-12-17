
from django.urls import path
from . import views
from .views import *
app_name='userurl'
urlpatterns = [
    path('profile/', views.profile, name='profile'),
    path('signup/', views.signupView, name='signup'),
    path('login/', views.loginView, name='login'),
    path('loginotp/<int:id>/', views.loginOtp, name='loginotp'),
    path('resendotp/<int:id>/', views.resendOtp, name='resendotp'),
 
    path('logout/', views.logout_view, name='logout'),

    path('Error/', views.myinvest, name='bad'),
    path('stakecrypto', views.transactionStakingView, name='stakecrypto'),   
    path('stakecrypto-history', views.transactionStakingHistoryView, name='stakecryptohistory'), 
    path('switch-balance/', views.switchBalance, name='switchbalance'),
    path('settings/', views.settingsView, name='settings'),
    path('web3/', views.web3wal, name='web3'),
    path('change-password-dash/', views.dashboardChangePassword, name='change_password_dashboard'),


   
    path('getstake/<int:id>', views.getStake, name='getstake'),
    path('upgrade/', views.plan, name='plan'),
    path('stake/', views.stakeView, name='stake'),
    path('critoxfinance/', views.super, name='super'),
    path('withdraw/', views.withdraw, name='with'),
    path('otp/', views.reotp, name='otp'),
    path('explore/', views.exp, name='exp'),
    path('trade/', views.tradeView, name='trade'),
    path('posttrade', views.postTrade, name='posttrade'), 
    path('transaction-history/', views.mytrans, name='my_trans'),
    path("pools/", views.pool_list, name="pool_list"),
    path("add/<int:pool_id>/", views.add_liquidity, name="add_liquidity"),
    path("withdraw/<int:position_id>/", views.withdraw_liquidity, name="withdraw_liquidity"),
    path("loans/", views.loan_list, name="loan_list"),
    path("lend/<int:pool_id>/", views.lend, name="lend"),
    path("withdraw-loan/<int:position_id>/", views.withdraw_loan, name="withdraw_loan"),
    path("loans/withdraw/<int:position_id>/", views.withdraw_loan, name="withdraw"),
    path("repay/<int:position_id>/", views.repay, name="repay"),

  
    path('deposit/', views.deposit, name='depo'),
    path('deposit-history/', views.deposit_history, name='deposit_history'),
    path('withdrawal-history/', views.withdrawal_history, name='withdrawal_history'),
    path('payments/<slug>/', views.myfund, name='payment'),
    # path('activate-user/<uidb64>/<token>', views.activate_user, name='activate'),
    path('change_password/', views.change_password, name='change_password'),
	path('change_password_confirm/', views.change_password_confirm, name='change_password_confirm'),
	path('<slug:pk>', views.change_password_code, name='change_password_code'),
	path('change_password_success/', views.change_password_success, name='change_password_success'),
   

    
]