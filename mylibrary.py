## Business Logic ---------------------------------------------------------------------
## This file stores functions that implement the business logic.
## 1) calculate_total: Takes in the number of adults and children and returns the total price. 
## Currently, it returns 0,0. Modify the code so that it returns the total price of the tickets. 
##
## 2) audio_guides: Takes in the number of items and return the total price.
## Currently, it returns 0. Modify the code so that it returns the total price according to the number of items. 
## ------------------------------------------------------------------------------------

def calculate_total( adults, children ):
    ADULT_PRICE = 10
    CHILD_PRICE = 5
    return adults * ADULT_PRICE, children * CHILD_PRICE

def audio_guides(items): 
    PRICE_PER_ITEM = 3
    return items * PRICE_PER_ITEM

def off_peak_discount(adults, children, items, ticket_type, total_price):
    if ticket_type == "Off-Peak" and total_price > 0:
        total_price = total_price * 0.9
        return total_price, "10% Off-Peak Discount Applied", True
    return total_price, "", False

def group_discount(adults, children, items, ticket_type, total_price):
    # Check the bigger bundle first!
    if adults >= 5:
        # Regular price for 5 adults is $50 -> bundle is $40 (saves $10)
        savings = (5 * 10) - 40
        return total_price - savings, "5-Adult Group Bundle ($40) Applied", True
    elif adults >= 2 and children >= 1:
        # Regular price for 2 adults + 1 child is $25 -> bundle is $20 (saves $5)
        savings = (2 * 10 + 1 * 5) - 20
        return total_price - savings, "Family Group Bundle ($20) Applied", True
    return total_price, "", False

def bundle_price(adults, children, items, ticket_type, total_price):
    if adults >= 1 and items >= 1:
        # Regular price for 1 adult + 1 audio guide is $13 -> bundle is $11.50 (saves $1.50)
        savings = (10 + 3) - 11.50
        return total_price - savings, "Adult + Audio Guide Bundle ($11.50) Applied", True
    return total_price, "", False



## Make It Yours ---------------------------------------------------------------------
## You are now ready to design your own ticketing scheme 
## And modify the code so that the web application works according to your design. 
## ------------------------------------------------------------------------------------
