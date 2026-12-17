from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.models import User
from django.conf import settings
from django.utils import timezone
from django.utils.text import slugify
from django.contrib.auth import get_user_model
from datetime import datetime
from decimal import Decimal

import uuid
import string, random

def generate_referral_code():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))



class CustomUser(AbstractUser):
    fullname = models.CharField(max_length=50, default='', blank=True, null=True)
    phone = models.CharField(max_length=50, default='', blank=True, null=True)
    country = models.CharField(max_length=50,default='', blank=True, null=True)
    image = models.FileField(null=True,blank=True,default='https://specie-admin-template.multipurposethemes.com/images/avatar/avatar-1.png')
    accountbalance = models.CharField(max_length=50,default='0')
    demobalance = models.CharField(max_length=50,default='50000')
    totalprofit = models.CharField(max_length=50,default='0')
    totaldeposit = models.CharField(max_length=50,default='0')

    
    totalrefbonus = models.CharField(max_length=50,default='0')
    totalbonus = models.CharField(max_length=50,default='0')
    totalwithdrawals = models.CharField(max_length=50,default='0')
    amount_in_trade = models.CharField(max_length=50,default='0')
    available_amount = models.CharField(max_length=50,default='0')
    referral_code = models.CharField(max_length=10, null=True, blank=True)
    referred_by = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL, related_name='referral')

    @property
    def total_withdrawal(self):
        return self.totalwithdrawals

    @total_withdrawal.setter
    def total_withdrawal(self, value):
        self.totalwithdrawals = str(value)

    def save(self, *args, **kwargs):
        if not self.referral_code:
            while True:
                code = generate_referral_code()
                if not CustomUser.objects.filter(referral_code=code).exists():
                    self.referral_code = code
                    break
        super().save(*args, **kwargs)
    def __str__(self):
        return self.username

class Pay_method(models.Model):

    wallet = models.CharField(max_length=50)
    wallet_address = models.TextField(default='')
    wallet_qr_code = models.FileField(default='')
    def __str__(self): 
        return self.wallet

class Payment(models.Model): # deposit
    status_choices = (
    ('Processing', 'Processing'),
    ('Successful', 'Successful'),
    ('Failed', 'Failed'),
    )
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    name = models.CharField(max_length=50,default='0')
    price = models.CharField(max_length=50,default='0')
    wallet = models.CharField(max_length=500,default='0')
    image = models.FileField()
    status = models.CharField(max_length=20, choices=status_choices, default='Processing')
    created = models.DateTimeField(auto_now_add=True,blank=True,null=True)

    def save(self, *args, **kwargs):
        user = self.user 
        if self.status == 'Successful':
            user.accountbalance = float(user.accountbalance) + float(self.price)
            user.save()
        super(Payment, self).save(*args, **kwargs) 
    def __str__(self):
        return self.name

class Pin(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    pin = models.CharField(max_length=30, unique=True, blank=True)
    email = models.CharField(max_length=100, default='')
    active = models.BooleanField(default=False)
    approved = models.BooleanField(default=True)
    date = models.DateField(auto_now_add=True)
    time = models.TimeField(auto_now_add=True)
    def __str__(self):
        return self.pin
class Withdraw(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    amount = models.CharField(max_length=30, blank=True)
    coin = models.CharField(max_length=30, blank=True)
    wallet = models.CharField(max_length=100, default='')
    date = models.DateField(auto_now_add=True)
    time = models.TimeField(auto_now_add=True)
    def __str__(self):
        return self.user.username

class ChangePasswordCode(models.Model):
	user_email = models.EmailField(max_length=50)
	user_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

class ChangePassword(models.Model):
	new_password = models.CharField(max_length=50, blank = False, null = False)
	confirm_new_password = models.CharField(max_length=50, blank = False, null = False)


class Trade(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    coin = models.CharField(max_length=30, unique=True, blank=True)
    ammount = models.CharField(max_length=100, default='')
    date = models.DateField(auto_now_add=True)
    time = models.TimeField(auto_now_add=True)
    def __str__(self):
        return self.coin




class Plan(models.Model):
    name = models.CharField(max_length=50,default='')
    profit = models.CharField(max_length=50,default='0')
    amount = models.CharField(max_length=50,default='0')
    description = models.TextField(default='', blank=True, null=True)
    maxdeposit = models.CharField(max_length=50,default='0')
    mindeposit = models.CharField(max_length=50,default='0')
    # ref = models.CharField(max_length=50,default='0')
    # days = models.CharField(max_length=50,default='0')

    def __str__(self):
        return self.name

class Upgrade(models.Model):
    name = models.CharField(max_length=50,default='0')
    profit = models.CharField(max_length=50,default='0')
    mindeposit = models.CharField(max_length=50,default='0')
    def __str__(self):
        return self.name

class StakeCrypto(models.Model):
    name = models.CharField(max_length=50)
    day_14_roi = models.CharField(max_length=50)
    day_30_roi = models.CharField(max_length=50)
    month_2_roi = models.CharField(max_length=50)
    month_6_roi = models.CharField(max_length=50)
    month_12_roi = models.CharField(max_length=50)
    image = models.FileField()
    short_name = models.CharField(max_length=50)
    def __str__(self):
        return self.name

class StakeCurrency(models.Model):
    mode_choice = (
        ('crypto', 'crypto'),
        ('indices', 'indices'),
        ('stocks', 'stocks'),
        ('forex', 'forex'),
    )
    mode = models.CharField(choices=mode_choice, max_length=20)
    name = models.CharField(max_length=50)
    short_name = models.CharField(max_length=50)
    market_graph = models.TextField()

    def __str__(self):
        return self.name

class TransactionStaking(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    amount = models.CharField(max_length=100)
    currency = models.CharField(max_length=100)
    expected_profit = models.CharField(max_length=100, default='0')
    date = models.DateTimeField(default=timezone.now)  
    elapse = models.DateTimeField()   
    txId = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} - {self.amount} {self.currency}"

class TransactionHistory(models.Model):
    status_choice = (
        ('won', 'won'),
        ('loss', 'loss'),
        ('processing', 'processing'),
    )
    mode_choice = (
        ('buy', 'buy'),
        ('sell', 'sell'),        
    )
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    amount = models.CharField(max_length=100)
    mode = models.CharField(max_length=20, choices=mode_choice)
    trade_type  = models.CharField(max_length=20)
    symbol = models.CharField(max_length=100)
    units = models.CharField(max_length=20)
    trade_interval = models.CharField(max_length=100)
    trade_profit = models.CharField(max_length=100, default='0')
    status = models.CharField(max_length=100, choices=status_choice, default='processing')
    date = models.DateTimeField(auto_now_add=True)
    txId = models.TextField(blank=True, null=True)    

    def save(self, *args, **kwargs):
        user = self.user 
        if self.status == 'won':
            user.accountbalance = float(user.accountbalance) + float(self.trade_profit) + float(self.amount)
            user.save()
        super(TransactionHistory, self).save(*args, **kwargs) 
   

    class Meta:
        ordering = ['-id']


class OtpCode(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    code = models.CharField(max_length=50)


class WithdrawCode(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    code = models.CharField(max_length=10)
    amount = models.TextField()
    address = models.TextField()
    currency = models.CharField(max_length=100)


class Referrals(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    email = models.EmailField()
    date = models.DateTimeField(auto_now_add=True)

class Withdrawals(models.Model):
    status_choices = (
    ('Processing', 'Processing'),
    ('Successful', 'Successful'),
    ('Failed', 'Failed'),
    )
    status = models.CharField(max_length=20, choices=status_choices, default='Processing')
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    code = models.CharField(max_length=10)
    amount = models.TextField()
    address = models.TextField()
    date = models.DateTimeField(auto_now_add=True)
    currency = models.CharField(max_length=100)
    


# models.py
class LiquidityPool(models.Model):
    name = models.CharField(max_length=100)  # e.g., "ETH/USDT Pool"
    token_a = models.CharField(max_length=50)  # e.g., "ETH"
    token_b = models.CharField(max_length=50)  # e.g., "USDT"
    total_liquidity_a = models.DecimalField(max_digits=18, decimal_places=6, default=0)  # Total token A
    total_liquidity_b = models.DecimalField(max_digits=18, decimal_places=6, default=0)  # Total token B
    reward_rate = models.FloatField(default=0.05)  # e.g., 5% annualized reward
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class LiquidityPosition(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    pool = models.ForeignKey(LiquidityPool, on_delete=models.CASCADE)
    amount_a = models.DecimalField(max_digits=18, decimal_places=6)  # User’s contribution of token A
    amount_b = models.DecimalField(max_digits=18, decimal_places=6)  # User’s contribution of token B
    added_at = models.DateTimeField(auto_now_add=True)
    reward_earned = models.DecimalField(max_digits=18, decimal_places=6, default=0)

    def calculate_reward(self):
        added_at_aware = self.added_at.replace(tzinfo=timezone.utc)
        time_elapsed = Decimal((datetime.now(timezone.utc) - added_at_aware).total_seconds()) / Decimal(365 * 24 * 3600)  # Fraction of a year

        pool_share = Decimal(self.amount_a) / Decimal(self.pool.total_liquidity_a) if self.pool.total_liquidity_a > 0 else Decimal(0)

        reward = pool_share * Decimal(self.pool.reward_rate) * time_elapsed * Decimal(self.pool.total_liquidity_a)

        return round(reward, 6)

# models.py


class LendingPool(models.Model):
    name = models.CharField(max_length=100)  # e.g., "ETH Lending Pool"
    total_deposits = models.DecimalField(max_digits=18, decimal_places=6, default=0)
    total_loans = models.DecimalField(max_digits=18, decimal_places=6, default=0)
    interest_rate = models.FloatField(default=3.0)  # 3% annualized

    def __str__(self):
        return self.name

class LoanPosition(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    pool = models.ForeignKey(LendingPool, on_delete=models.CASCADE)
    deposit_amount = models.DecimalField(max_digits=18, decimal_places=6, default=0)  # Lent amount
    loan_amount = models.DecimalField(max_digits=18, decimal_places=6, default=0)    # Borrowed amount
    collateral_amount = models.DecimalField(max_digits=18, decimal_places=6, default=0)
    start_time = models.DateTimeField(auto_now_add=True)

    def calculate_interest_earned(self):
        if self.deposit_amount <= 0:
            return Decimal("0")
        time_elapsed = (timezone.now() - self.start_time).total_seconds() / (365 * 24 * 3600)  # Fraction of year
        share = self.deposit_amount / self.pool.total_deposits if self.pool.total_deposits > 0 else 0
        interest = share * self.pool.interest_rate * time_elapsed * self.pool.total_deposits
        return round(Decimal(interest), 6)

    def calculate_debt(self):
        if self.loan_amount <= 0:
            return Decimal("0")
        time_elapsed = (timezone.now() - self.start_time).total_seconds() / (365 * 24 * 3600)
        debt = self.loan_amount + (self.loan_amount * Decimal(self.pool.interest_rate) / 100 * Decimal(time_elapsed))
        return round(debt, 6)