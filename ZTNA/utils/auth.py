import bcrypt
import pyotp

def verify_password(input_password, hashed_password):
    return bcrypt.checkpw(input_password.encode('utf-8'), hashed_password)

def generate_otp():
    totp = pyotp.TOTP(pyotp.random_base32())
    return totp.now()

def verify_otp(input_otp, actual_otp):
    return input_otp == actual_otp

# --- utils/access_control.py ---
def verify_device(request, user):
    device = request.user_agent.string
    return device in user['authorized_devices']

def verify_location(request, user):
    ip_address = request.remote_addr
    return ip_address in user['allowed_ips']

def verify_role(user):
    return user['role'] == 'admin' or user['role'] == 'employee'