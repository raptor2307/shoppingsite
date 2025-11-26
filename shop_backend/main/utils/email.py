def mask_email(email):
    user, domain = email.split('@')
    return f"{user[0]}***@{domain[0]}***.{domain.split('.')[1]}"