
# Unit 2 - Q1
# Custom Billing Module

def calculate_discount(amount):
    if amount >= 5000:
        return amount * 0.10
    elif amount >= 2000:
        return amount * 0.05
    else:
        return 0

def calculate_gst(amount):
    return amount * 0.18

def generate_bill(amount):
    discount = calculate_discount(amount)
    after_discount = amount - discount
    gst = calculate_gst(after_discount)
    total = after_discount + gst

    return discount, gst, total
