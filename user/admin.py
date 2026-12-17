from django.contrib import admin
from .models import *



class CustomUserAdmin(admin.ModelAdmin):
    list_display = ['username',  'email']






admin.site.register(CustomUser, CustomUserAdmin)

admin.site.register(Pay_method)
admin.site.register(Payment)
admin.site.register(TransactionHistory)
admin.site.register(Trade)
admin.site.register(StakeCurrency)
admin.site.register(StakeCrypto)
admin.site.register(Upgrade)
admin.site.register(Plan)
admin.site.register(Withdraw)
admin.site.register(LiquidityPool)
admin.site.register(LiquidityPosition)
admin.site.register(LendingPool)
admin.site.register(LoanPosition)

class TransactionStakingAdmin(admin.ModelAdmin):
    list_display = ['user', 'amount', 'currency', 'expected_profit', 'date', 'elapse']

admin.site.register(TransactionStaking, TransactionStakingAdmin)
