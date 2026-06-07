def verify_device(request, user):
    device = request.user_agent.string
    return device in user['authorized_devices']

def verify_location(request, user):
    ip_address = request.remote_addr
    return ip_address in user['allowed_ips']

def verify_role(user):
    return user['role'] == 'admin' or user['role'] == 'employee'
