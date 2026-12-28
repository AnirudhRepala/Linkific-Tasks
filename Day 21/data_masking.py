def mask_name(name):
    return name[0] + "*" * (len(name) - 1)

def mask_email(email):
    username, domain = email.split("@")
    return username[0] + "*" * (len(username) - 1) + "@" + domain

def mask_phone(phone):
    return "*" * (len(phone) - 4) + phone[-4:]


# Sample synthetic data
name = "Anirudh"
email = "anirudh@example.com"
phone = "9876543210"

print("Original Name:", name)
print("Masked Name:", mask_name(name))

print("\nOriginal Email:", email)
print("Masked Email:", mask_email(email))

print("\nOriginal Phone:", phone)
print("Masked Phone:", mask_phone(phone))