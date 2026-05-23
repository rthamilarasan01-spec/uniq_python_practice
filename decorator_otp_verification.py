#decorator otp verification
def otp_verification(func):
    def wrapper():
        user_otp=0
        sent_otp=1234
        try:
            user_otp = int(input('Enter your OTP: '))
        except ValueError:
            pass
        if user_otp == sent_otp:
            func()
        else:
            print('OTP verification failed.')
    return wrapper
@otp_verification
def payment():
    print('Payment Successful')
payment()