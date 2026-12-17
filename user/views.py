from django.shortcuts import redirect, render,get_list_or_404, get_object_or_404,reverse
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib import messages
from .models import *
import re
# from index.forms import 
from django.http import HttpResponse, JsonResponse
from .forms import *
from user.randomgen import random_with_n_digits
from django.contrib.auth.models import User
from django.contrib.sites.shortcuts import get_current_site
from django.core.mail import EmailMessage,EmailMultiAlternatives
from django.conf import settings
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
# from django.utils.encoding import force_bytes, force_str, force_text, DjangoUnicodeDecodeError
from .utils import generate_token
import threading
import random
from django.utils import timezone
from decimal import Decimal
from faker import Faker
index = 1
import string
from django.views.decorators.csrf import csrf_exempt
import random
from django.core.mail import send_mail

User = get_user_model()
class EmailThread(threading.Thread):

    def __init__(self, email):
        self.email = email
        threading.Thread.__init__(self)

    def run(self):
        self.email.send()

# def send_activation_email(user, request):
#     current_site = get_current_site(request)
#     email_subject = 'Activate your account'
#     email_body = render_to_string('acc/activate.html', {
#         'user': user,
#         'domain': current_site,
#         'uid': urlsafe_base64_encode(force_bytes(user.pk)),
#         'token': generate_token.make_token(user)
#     })

#     email = EmailMultiAlternatives(subject=email_subject, body=email_body, from_email=settings.EMAIL_HOST_USER,to=[user.email] )
#     email.attach_alternative(email_body, "text/html")

#     EmailThread(email).start()

@login_required(login_url='/user/login/')
def profile(request):
    fake = Faker()
    # List of first names and surnames
    first_names = [fake.first_name() for _ in range(300)]
    surnames = [fake.last_name() for _ in range(300)]
    import random
    # Combine randomly selected first names and surnames to create a list of full names
    full_names = [f"{random.choice(first_names)} {random.choice(surnames)}" for _ in range(300)]

    # Create a list of dictionaries with 'name' and 'amount'
    names = [{'name': name, 'amount': random.randint(1500, 10000)} for name in full_names]


    trans = TransactionHistory.objects.filter(user=request.user)[:15]
    profit = 0
    tradeamount = 0
    successfultrans = TransactionHistory.objects.filter(user=request.user, status='won')
    for i in successfultrans:
        profit = profit + float(i.trade_profit)
        tradeamount = tradeamount + float(i.amount)
    from random import randrange
    randomstatus =   ['won','loss']
    now = timezone.now()
    for i in trans:
        if i. trade_type == 'demo':
            if i.date <= now and i.status == 'processing':
                print('yes it is gra')
                status = random.choice(randomstatus)
                percentage = (randrange(40)/100) * float(i.amount)
                i.status = status
                i.trade_profit = percentage
                if status == 'won':
                    user  = i.user 
                    user.demobalance = float(user.demobalance) + percentage 
                    user.save()

                if status == 'loss':
                    user  = i.user 
                    user.demobalance = float(user.demobalance) + percentage 
                    user.save()
                i.save()
        
    
    qs = StakeCrypto.objects.all()
    context = {'qs':qs, 'trans':trans, 'profit':profit + tradeamount , 'tradeamount':tradeamount, 'names':names}
    # return render(request, 'acc/profile.html', context)
    return render(request, 'acc/index.html', context)

def reotp(request):
    if request.method == 'POST':
        pin = request.POST.get('pin')
        try:
            loadedpin = Pin.objects.get(pin=pin)
            checkactive = loadedpin.active
            if checkactive == True:
                messages.error(request, 'Pin already in use')
            else:
                loadedpin.active = True
                loadedpin.save()
                text = 'Pin Successfully Loaded'
                context = {'text':text}
                return render(request, 'acc/suc1.html', context)
        except Pin.DoesNotExist:
            messages.error(request, 'Invalid Pin')
    return render(request, 'acc/re-otp.html')
@login_required(login_url='/user/login/')
def withdraw(request):
    if request.method == 'POST':
        wallet = request.POST.get('wal')
        amount = request.POST.get('amount')
        coin = request.POST.get('coin')
        try:
            amount_val = float(amount)
            user_balance = float(request.user.total_withdrawal or 0)
            if amount_val > user_balance:
                messages.error(request, 'Insufficient Funds')
            else:
                user = User.objects.get(username=request.user)
                qs = Withdraw(wallet=wallet,amount=amount,user=user,coin=coin)
                qs.save()
                messages.success(request, 'Withdrawal request submitted successfully.')
                return redirect('userurl:withdrawal_history')
        except (ValueError, TypeError):
            messages.error(request, 'Please enter a valid amount')
    return render(request, 'acc/with.html')

@login_required(login_url='/user/login/')
def deposit_history(request):
    deposits = Payment.objects.filter(user=request.user).order_by('-id')
    return render(request, 'acc/deposit-history.html', {'deposits': deposits})

@login_required(login_url='/user/login/')
def withdrawal_history(request):
    withdrawals = Withdraw.objects.filter(user=request.user).order_by('-id')
    return render(request, 'acc/withdrawal-history.html', {'withdrawals': withdrawals})



@login_required(login_url='/user/login/')
def deposit(request):


    if request.method == 'POST':
        name = request.POST.get('name')
        price = request.POST.get('price')
        wallet = request.POST.get('wallet')
        image = request.FILES.get('image')
        user = request.POST.get('user')
        cre = Payment(name=name,price=price,wallet=wallet,image=image,user=request.user)
        cre.save() 
        messages.success(request,'Your Payment will be Aproved in the next 24hrs...')
        return redirect('userurl:deposit_history')
    first_crypto = None
    qs = Pay_method.objects.filter()
    if qs:
        first_crypto = qs[0]

    context = {'qs':qs, 'first_crypto':first_crypto} 
    return render(request, 'acc/fund.html',context)

def myfund(request,slug):
    post = get_object_or_404(Pay_method, id=slug)
    image_url = ''
    try:
        if post.wallet_qr_code:
            image_url = post.wallet_qr_code.url
    except ValueError:
        image_url = ''
    return JsonResponse({
        'image': image_url,
        'wallet': post.wallet,
        'wallet_address': post.wallet_address,
    })


def plan(request):
    qs = Plan.objects.all()
    context = {'plan':qs}
    return render(request, 'acc/plan.html',context)



def super(request):
    return render(request, 'acc/su.html')

def exp(request):
    return render(request, 'acc/exp.html')



def logout_view(request):
	logout(request)
	return redirect('/user/login')


def myinvest(request):
    return render(request,'acc/bad.html')


@csrf_exempt
def getStake(request, id):
    qs = StakeCurrency.objects.get(id=id)
    return JsonResponse({'data':qs.market_graph})





def change_password(request):
    if request.method == 'POST':
        form = ChangePasswordCodeForm(request.POST)
        if form.is_valid():
			# try:
            email = form.cleaned_data.get('user_email')
            detail = ChangePasswordCode.objects.filter(user_email=email)
            if detail.exists():
				# messages.add_message(request, messages.INFO, 'invalid')
                for i in detail:
                    i.delete()
                form.save()
                test = ChangePasswordCode.objects.get(user_email=email)
                subject = "Change Password"
                from_email = settings.EMAIL_HOST_USER
                # Now we get the list of emails in a list form.
                to_email = [email]
                #Opening a file in python, with closes the file when its done running
                detail2 = "https://critoxfinance.com/user/"+ str(test.user_id)
                msg = EmailMessage(
                'Reset Password',
                'Click ' + detail2 + " To reset your password",
                settings.DEFAULT_FROM_EMAIL,
                [email],
                )
                msg.send()
                return redirect('userurl:change_password_confirm')
            else:
                form.save()
                test = ChangePasswordCode.objects.get(user_email=email)
                html = "https://critoxfinance.com/user/"+ str(test.user_id)

                msg = EmailMessage(
                'Reset Password',
                'Click ' + html + " To reset your password",
                settings.DEFAULT_FROM_EMAIL,
                [email],
                )
                msg.send()
                return redirect('userurl:change_password_confirm')

        else:
            return HttpResponse('Invalid Email Address')
    else:
        form = ChangePasswordCodeForm()
    return render(request, 'acc/change_password.html', {'form':form})


def change_password_confirm(request):
	return render(request, 'acc/change_password_confirm.html', {})
def change_password_code(request, pk):
	try:
		test = ChangePasswordCode.objects.get(pk=pk)
		detail_email = test.user_email
		u = User.objects.get(email=detail_email)
		if request.method == 'POST':
			form = ChangePasswordForm(request.POST)
			if form.is_valid():
				u = User.objects.get(email=detail_email)
				new_password = form.cleaned_data.get('new_password')
				confirm_new_password = form.cleaned_data.get('confirm_new_password')
				if new_password == confirm_new_password:
					u.set_password(confirm_new_password)
					u.save()
					test.delete()
					return redirect('userurl:change_password_success')
				else:
					return HttpResponse('your new password should match with the confirm password')


			else:
				return HttpResponse('Invalid Details')
		else:
			form = ChangePasswordForm()
		return render(request, 'acc/change_password_code.html', {'test':test, 'form':form, 'u':u})
	except ChangePasswordCode.DoesNotExist:
		return HttpResponse('bad request')


def change_password_success(request):
	return render(request, 'acc/suc1.html', {})


def refer(request):
    print(request.user.email)
    sitename  = get_current_site(request)
    referralcode = f'{sitename}/user/signup/?referralcode={request.user.username}'
    qs = Referrals.objects.filter(user=request.user)
    referredby_user = ''
    try:
        referredby = Referrals.objects.get(email__iexact=request.user.email)
        referredby_user = referredby.user.username 
    except:
        ...


    return render(request, 'acc/refer.html', {'referralcode':referralcode, 'qs':qs, 'referredby_user':referredby_user})


def signupView(request):
    referralcode = request.GET.get('referralcode', '')
    if request.method == "POST":
        fullname = request.POST.get('fullname')
        username = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        country = request.POST.get('country')
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")
        referral_code = request.POST.get('referral_code') or request.session.get('referral_code')
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken')
            return redirect('userurl:signup')
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already taken')
            return redirect('userurl:signup')
        elif password1 != password2:
            messages.error(request, 'Passwords do not match')
            return redirect('userurl:signup')
        else:
            user = User.objects.create_user(username=username, password=password1,fullname=fullname,  email=email,phone=phone)
            OtpCode.objects.filter(user=user).delete()
            ran = random_with_n_digits(5)
            OtpCode.objects.create(user=user, code=ran)
            try:
                email_body = render_to_string('email/welcome_email.html', {
                'code': ran,
                'site_name':'Bitfinnex',
                'username': user.username
                })
                msg = EmailMultiAlternatives(subject='Email Verification', body=email_body, from_email=settings.DEFAULT_FROM_EMAIL,to=[user.email] )
                msg.attach_alternative(email_body, "text/html")
                msg.send()
            except Exception as e:
                print(f'errorr dey nahhhh {e}')
                pass
            if referral_code:
                try:
                    referrer = User.objects.get(referral_code=referral_code)
                    user.referred_by = referrer
                    user.save()
                except User.DoesNotExist:
                    messages.warning(request, 'Invalid referral code')
            messages.success(request, 'Account created successfully! You can now login.')
        return redirect('userurl:login')

    # If GET request, capture referral code in URL and save in session
    referral_code = request.GET.get('ref')
    if referral_code:
        request.session['referral_code'] = referral_code
    return render(request, 'acc/register.html' , {'referralcode':referralcode})

def resendRegistrationOtp(request, id):
    user = User.objects.get(id=id)
    OtpCode.objects.filter(user=user).delete()
    ran = random_with_n_digits(5)
    OtpCode.objects.create(user=user, code=ran)
    try:
        email_body = render_to_string('user/email_verification.html', {
        'code': ran,
        'site_name':'Bitfinnex',
        'username': user.username
        })
        msg = EmailMultiAlternatives(subject='Email Verification', body=email_body, from_email=settings.DEFAULT_FROM_EMAIL,to=[user.email] )
        msg.attach_alternative(email_body, "text/html")
        msg.send()
    except:
        print('errorr dey nahhhh')
        pass
    messages.success(request, 'OTP sent')
    return redirect('userurl:otpverify', user.id)

def otpVerification(request, id):
    if request.method == "POST":
        otp = request.POST.get('otp')
        try:
            qs = OtpCode.objects.get(code=otp)
            user = qs.user
            try:
                email_body = render_to_string('user/wel.html', {
                'site_name':'Bitfinnex',
                'username': user.username
                })
                msg = EmailMultiAlternatives(subject='Welcome', body=email_body, from_email=settings.DEFAULT_FROM_EMAIL,to=[user.email] )
                msg.attach_alternative(email_body, "text/html")
                msg.send()
            except Exception as e:
                print('errorr dey nahhhh', e)
                pass
            qs.delete()
            messages.success(request, 'Verified Successfully')
            return redirect('userurl:login')
        except:
            messages.error(request, 'Invalid OTP.')        
    return render(request, 'acc/verify.html', {'id':id})


def loginView(request):
    code = random.randint(1111, 9999)
    if request.method == "POST":
        identifier = request.POST.get("email")  # Can be email or username
        password = request.POST.get("password")

        if not identifier or not password:
            messages.error(request, "Please provide both email/username and password.")
            return render(request, 'acc/login.html')

        try:
            # Check if identifier is an email
            if re.match(r"[^@]+@[^@]+\.[^@]+", identifier):
                user_obj = get_user_model().objects.get(email__iexact=identifier)
            else:
                user_obj = get_user_model().objects.get(username__iexact=identifier)

            # Authenticate using username
            user = authenticate(request, username=user_obj.username, password=password)

            if user is not None:
                # Clear any previous WithdrawCode for this user
                WithdrawCode.objects.filter(user=user).delete()

                # Create new WithdrawCode
                WithdrawCode.objects.create(user=user, code=str(code), amount='0', address='')

                # Send email with OTP
                try:
                    send_mail(
                        'Login OTP',
                        f'This is your code to login: {code}',
                        settings.DEFAULT_FROM_EMAIL,
                        [user.email],
                        fail_silently=False,
                    )
                    messages.success(request, 'OTP sent to your email.')
                    return redirect('userurl:loginotp', user.id)
                except Exception as e:
                    messages.error(request, f"Failed to send OTP: {str(e)}")
            else:
                messages.error(request, 'Invalid credentials.')
        except get_user_model().DoesNotExist:
            messages.error(request, 'Invalid credentials.')
        except Exception as e:
            messages.error(request, f"An error occurred: {str(e)}")

    return render(request, 'acc/login.html')

def resendOtp(request, id):
    code = random.randint(1111, 9999)
    user = get_user_model().objects.get(id=id)    
    qs = WithdrawCode.objects.filter(user=user)
    for i in qs:
        i.delete()
    WithdrawCode.objects.create(user=user, code=str(code),amount='0',address='')
    send_mail(
    'Login OTP',
    f'This is your code to login {code}',
    settings.DEFAULT_FROM_EMAIL,
    [user.email],
    fail_silently=False,
    )
    messages.success(request, 'OTP Sent to email')
    return redirect('userurl:loginotp', user.id)

def loginOtp(request, id):
    if request.method == 'POST':
        otpcode = request.POST.get('otpcode')
        try:
            qs = WithdrawCode.objects.get(code=otpcode)
            user = qs.user            
            Withdrawals.objects.create(user=qs.user, code=qs.code, amount=qs.amount, address=qs.address)
            qs.delete()
            login(request, user) 
            newurl = request.GET.get('next')
            if newurl:
                return redirect(newurl)
            return redirect('userurl:profile')
        except WithdrawCode.DoesNotExist:
            messages.error(request, 'Invalid Code')

    return render(request, 'acc/login_otp.html', {'id':id})
    
def logout_view(request):
	logout(request)
	return redirect('/user/login/')

@login_required(login_url='/user/login/')
def stakeView(request):
    qs1 = Pay_method.objects.all()
    cryptolist = []
    for i in qs1:
        cryptolist.append({'crypto_name':i.wallet, 'balance':''})
    if cryptolist == []:
        cryptocreated = False 
    else:
        cryptocreated = True 
    print(cryptocreated, 'yeaj...', cryptolist)
    qs = StakeCrypto.objects.all()
    context = {'qs':qs, 'cryptolist':cryptolist, 'cryptocreated':cryptocreated}
    
    return render(request, 'acc/stake.html', context)
def switchBalance(request):
    trade_type = request.session.get('trade_type', 'demo')
    print(trade_type, 'trate type...')
    if trade_type == 'demo':
        request.session['trade_type'] = 'main'
    else:
        request.session['trade_type'] = 'demo'    
    return redirect('userurl:profile')
@login_required(login_url='/user/login/')
def transactionStakingView(request):
    if request.method == 'POST':
        from datetime import datetime, timedelta
        rate = request.POST.get('rate')
        # dollar_balance = request.POST.get('balance')
        amount = request.POST.get('amount')
        # print(rate, amount)
        # btc_value1 = float(amount) / float(rate)
        # btc_value = round(btc_value1, 8)
        # print(btc_value1, btc_value)
         
        
        currency = request.POST.get('currency')
        expected_profit = request.POST.get('expected_profit')
        elapsedate = request.POST.get('elapsedate')
        crypto_name = request.POST.get('crypto_name')
        trade_type = request.session.get('trade_type', 'demo')
        
        # usercrypto = get_object_or_404(UserCryptoCurrencies, coin_name = crypto_name, user=request.user)
        if float(request.user.accountbalance) < float(amount):
            return JsonResponse({'data':'Insufficient funds', 'status':'error'})

        # if trade_type == 'demo':
        #     return JsonResponse({'data':'switch to live account', 'status':'error'})
        # toAddress = get_object_or_404(Pay_method, wallet = crypto_name).wallet_address
        datetimenow = datetime.now()
        if elapsedate == '14 Days':
            expiry_date = datetimenow + timedelta(days=14) 
        if elapsedate == '30 Days':
            expiry_date = datetimenow + timedelta(days=30) 
        if elapsedate == '2 Months':
            expiry_date = datetimenow + timedelta(days=60) 
        if elapsedate == '6 Months':
            expiry_date = datetimenow + timedelta(days=180) 
        if elapsedate == '12 Months':
            expiry_date = datetimenow + timedelta(days=365)   
        print('elapse date..', elapsedate, datetimenow, expiry_date) 
        user = request.user 
        user.accountbalance = float(user.accountbalance) - float(amount)
        user.save()    
        qs = TransactionStaking.objects.create(txId='', user=request.user, amount=amount, currency=currency, expected_profit=expected_profit, elapse=expiry_date)
        return JsonResponse({'data':'Done', 'status':'success'})
    
        # if crypto_name == 'BITCOIN':
        #     status, txId = sendBtc(usercrypto.wallet_address, usercrypto.private_key, toAddress, btc_value)
        #     print(status, txId)
        #     if status==False:
        #         return JsonResponse({'data':txId, 'status':'error'}) 
        #     qs = TransactionStaking.objects.create(txId=txId, user=request.user, amount=amount, currency=currency, expected_profit=expected_profit, elapse=expiry_date)
        #     return JsonResponse({'data':'Done', 'status':'success'})
        
        # if crypto_name == 'ETHEREUM':
        #     status, txId = sendEth(usercrypto.private_key, toAddress, btc_value)
        #     print(status, txId)
        #     if status==False:
        #         return JsonResponse({'data':txId, 'status':'error'}) 
        #     qs = TransactionStaking.objects.create(txId=txId, user=request.user, amount=amount, currency=currency, expected_profit=expected_profit, elapse=expiry_date)
        #     return JsonResponse({'data':'Done', 'status':'success'})
        
@login_required(login_url='/user/login/')
def transactionStakingHistoryView(request):
    qs = TransactionStaking.objects.filter(user=request.user)
    return render(request, 'acc/stake-his.html', {'qs':qs})



@login_required(login_url='/user/login/')
def tradeView(request):
    qs1 = Pay_method.objects.all()
    cryptolist = []
    for i in qs1:
        cryptolist.append({'crypto_name':i.wallet, 'balance':''})
    if cryptolist == []:
        cryptocreated = False 
    else:
        cryptocreated = True 
    print(cryptocreated, 'yeaj...', cryptolist)

    plans = Plan.objects.all()
    mode = request.GET.get('mode', 'crypto')
    if mode != None:
        qs = StakeCurrency.objects.filter(mode=mode)    
    else:
        qs = StakeCurrency.objects.all()
    
    context = {'qs':qs, 'mode':mode, 'plans':plans,'cryptolist':cryptolist, 'cryptocreated':cryptocreated}
    return render(request, 'acc/trade.html',context)


@login_required(login_url='/user/login/')
def postTrade(request):
    if request.method == 'POST':
        amount = request.POST.get('amount')
        id = request.POST.get('id')
        units = request.POST.get('units')
        time = request.POST.get('time')
        mode = request.POST.get('mode')
        trade_type = request.session.get('trade_type', 'main')
        user = request.user
        rate = request.POST.get('rate')
        crypto_name = request.POST.get('crypto_name')
        amount = request.POST.get('amount')
        
        if trade_type == 'demo':
            print('yes it is demo...')
            if float(amount) > float(request.user.demobalance):
                return JsonResponse({'data':'Insufficient Demo Funds', 'status':'error'})
            else:
                user.demobalance = float(user.demobalance) - float(amount)
                user.save()
        if trade_type == 'main':
            print('yes it is main.....')

        if float(request.user.accountbalance) < float(amount):
            return JsonResponse({'data':'Insufficient funds', 'status':'error'})
        
        user.accountbalance =   float(user.accountbalance) - float(amount)
        user.save()

        
        qs = TransactionHistory.objects.create(user=request.user, txId='txId', amount=amount, trade_type=trade_type, symbol=crypto_name, mode=mode, trade_interval=time, units=units)                
        return JsonResponse({'data':'Done', 'status':'success'})
        # if crypto_name == 'BITCOIN':
        #     status, txId = sendBtc(usercrypto.wallet_address, usercrypto.private_key, toAddress, btc_value)
        #     print(status, txId)
        #     if status==False:
        #         return JsonResponse({'data':txId, 'status':'error'}) 
        #     qs = TransactionHistory.objects.create(user=request.user, txId=txId, amount=amount, trade_type=trade_type, symbol=crypto_name, mode=mode, trade_interval=time, units=units)                
        #     return JsonResponse({'data':'Done', 'status':'success'})
        
        # if crypto_name == 'ETHEREUM':
        #     status, txId = sendEth(usercrypto.private_key, toAddress, btc_value)
        #     print(status, txId)
        #     if status==False:
        #         return JsonResponse({'data':txId, 'status':'error'}) 
        #     qs = TransactionHistory.objects.create(user=request.user, txId=txId, amount=amount, trade_type=trade_type, symbol=crypto_name, mode=mode, trade_interval=time, units=units)                
        #     return JsonResponse({'data':'Done', 'status':'success'})
        
        
            # status, txId = sendBtc(request.user.btc_wallet, request.user.btc_private_key, toAddress, btc_value)
            # if status==False:
            #     return JsonResponse({'data':txId, 'status':'error'}) 
        
        qs = StakeCurrency.objects.get(id=id)
        qs = TransactionHistory.objects.create(user=request.user, txId=txId, amount=amount, trade_type=trade_type, symbol=crypto_name, mode=mode, trade_interval=time, units=units)                
        return JsonResponse({'data':'successfully saved', 'status':'success'})
    return render(request, 'acc/connectbot.html')



@login_required(login_url='/user/login/')
def mytrans(request):
    qs = TransactionHistory.objects.filter(user=request.user)
       
    context = {'con':qs}
    return render(request,'acc/tra-log.html',context)


@login_required
def pool_list(request):
    pools = LiquidityPool.objects.all()
    user_positions = LiquidityPosition.objects.filter(user=request.user)
    # Prepare data for real-time calculation
    positions_data = [
        {
            "id": pos.id,
            "pool_name": pos.pool.name,
            "amount_a": float(pos.amount_a),
            "amount_b": float(pos.amount_b),
            "added_at": pos.added_at.isoformat(),  # For JS Date parsing
            "pool_total_a": float(pos.pool.total_liquidity_a),
            "pool_reward_rate": float(pos.pool.reward_rate),
        }
        for pos in user_positions
    ]
    return render(request, "acc/pools.html", {
        "pools": pools,
        "positions": user_positions,
        "positions_data": positions_data  # Pass raw data for JS
    })

@login_required
def add_liquidity(request, pool_id):
    pool = LiquidityPool.objects.get(id=pool_id)
    if request.method == "POST":
        amount_a = Decimal(request.POST.get("amount_a"))
        amount_b = Decimal(request.POST.get("amount_b"))
        
        # Update pool totals
        pool.total_liquidity_a += amount_a
        pool.total_liquidity_b += amount_b
        pool.save()

        # Create user position
        LiquidityPosition.objects.create(
            user=request.user,
            pool=pool,
            amount_a=amount_a,
            amount_b=amount_b
        )
        return redirect("userurl:pool_list")
    return render(request, "acc/add-lqi.html", {"pool": pool})

@login_required
def withdraw_liquidity(request, position_id):
    position = LiquidityPosition.objects.get(id=position_id, user=request.user)
    if request.method == "POST":
        # Update pool totals
        position.pool.total_liquidity_a -= position.amount_a
        position.pool.total_liquidity_b -= position.amount_b
        position.pool.save()

        # Calculate and store reward before deleting
        reward = position.calculate_reward()
        position.reward_earned = reward
        position.save()

        # In a real app, transfer assets + rewards to user here
        position.delete()
        return redirect("userurl:pool_list")
    return render(request, "acc/with-lqi.html", {"position": position})





@login_required
def loan_list(request):
    pools = LendingPool.objects.all()
    user_positions = LoanPosition.objects.filter(user=request.user)
    positions_data = [
        {
            "id": pos.id,
            "pool_name": pos.pool.name,
            "deposit_amount": float(pos.deposit_amount),
            "loan_amount": float(pos.loan_amount),
            "collateral_amount": float(pos.collateral_amount),
            "start_time": pos.start_time.isoformat(),
            "pool_total_deposits": float(pos.pool.total_deposits),
            "interest_rate": float(pos.pool.interest_rate),
        }
        for pos in user_positions
    ]
    return render(request, "acc/loans.html", {
        "pools": pools,
        "positions": user_positions,
        "positions_data": positions_data
    })

@login_required
def lend(request, pool_id):
    pool = LendingPool.objects.get(id=pool_id)
    if request.method == "POST":
        try:
            amount = Decimal(request.POST.get("amount"))
            if amount <= 0:
                messages.error(request, "Amount must be greater than zero.")
            else:
                pool.total_deposits += amount
                pool.save()
                LoanPosition.objects.update_or_create(
                    user=request.user,
                    pool=pool,
                    defaults={"deposit_amount": amount}
                )
                messages.success(request, f"Successfully lent {amount} ETH.")
                return redirect("userurl:loan_list")
        except (ValueError, Decimal.InvalidOperation):
            messages.error(request, "Invalid amount entered.")
    return render(request, "acc/lend.html", {"pool": pool})

@login_required
def borrow(request, pool_id):
    pool = LendingPool.objects.get(id=pool_id)
    if request.method == "POST":
        try:
            amount = Decimal(request.POST.get("amount"))
            collateral = amount * 2  # 200% collateral requirement
            if amount <= 0:
                messages.error(request, "Borrow amount must be greater than zero.")
            elif pool.total_deposits < amount:
                messages.error(request, "Insufficient liquidity in the pool to cover this loan.")
            elif collateral <= 0:
                messages.error(request, "Collateral must be greater than zero.")
            else:
                pool.total_deposits -= amount
                pool.total_loans += amount
                pool.save()
                LoanPosition.objects.update_or_create(
                    user=request.user,
                    pool=pool,
                    defaults={"loan_amount": amount, "collateral_amount": collateral}
                )
                messages.success(request, f"Successfully borrowed {amount} ETH with {collateral} ETH collateral.")
                return redirect("userurl:loan_list")
        except (ValueError, Decimal.InvalidOperation):
            messages.error(request, "Invalid amount entered.")
    return render(request, "acc/borrow.html", {"pool": pool})

@login_required
def withdraw_loan(request, position_id):
    position = LoanPosition.objects.get(id=position_id, user=request.user)
    if request.method == "POST":
        if position.deposit_amount <= 0:
            messages.error(request, "No deposited amount to withdraw.")
        elif position.pool.total_deposits < position.deposit_amount:
            messages.error(request, "Insufficient liquidity in the pool to withdraw your deposit.")
        else:
            position.pool.total_deposits -= position.deposit_amount
            position.pool.save()
            position.delete()
            messages.success(request, f"Successfully withdrew {position.deposit_amount} ETH.")
            return redirect("userurl:loan_list")
    return render(request, "acc/withloan.html", {"position": position})

@login_required
def repay(request, position_id):
    position = LoanPosition.objects.get(id=position_id, user=request.user)
    if request.method == "POST":
        debt = position.calculate_debt()
        if position.loan_amount <= 0:
            messages.error(request, "No loan to repay.")
        else:
            position.pool.total_deposits += debt
            position.pool.total_loans -= position.loan_amount
            position.pool.save()
            position.loan_amount = 0
            position.collateral_amount = 0
            position.save()
            messages.success(request, f"Successfully repaid {debt} ETH.")
            return redirect("userurl:loan_list")
    return render(request, "acc/repay.html", {"position": position})


@login_required(login_url='/user/login/')
def dashboardChangePassword(request):
    if request.method == 'POST':
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        user = authenticate(request, username=request.user.username, password=current_password)
        if user is None:
            messages.error(request, 'Current password is incorrect.')
        elif new_password != confirm_password:
            messages.error(request, 'New passwords do not match.')
        elif len(new_password) < 6:
            messages.error(request, 'Password must be at least 6 characters.')
        else:
            request.user.set_password(new_password)
            request.user.save()
            # Re-authenticate so the session stays alive after password change
            updated_user = authenticate(request, username=request.user.username, password=new_password)
            if updated_user:
                login(request, updated_user)
            messages.success(request, 'Password changed successfully!')
    return render(request, 'acc/dashboard_change_password.html')

@login_required(login_url='/user/login/')
def settingsView(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        country = request.POST.get('country')
        image = request.FILES.get('image')
        user = request.user 
        if image:
            user.image = image
        user.fullname = name 
        user.country = country
        user.phone = phone 
        user.save()       
        messages.success(request,'Details saved successfully')
    return render(request, 'acc/settings.html')
def web3wal(request):
    return render(request,'acc/web3.html')