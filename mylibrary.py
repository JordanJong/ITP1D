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

def off_peak_discount(ticket_type, total_price):  ##If user selected off-peak ticket, apply 10% discount to the total price
    if ticket_type == "Off-Peak":
        discount = 0.1 * total_price
        return total_price - discount, True 
    else:
        return total_price, False

def group_discount(adults, children):             ## If user buys 2 adult tickets and 1 child ticket, apply a bundle price of $20
    if adults >= 2 and children >= 1:
        return 20
    elif adults >= 5:                             ##If more than 5 adults tickets, priced it at $40
        return 40

def bundle_price(adults,items):                 ## One adult + one audio guide = $11.50
    if adults >= 1 and items >= 1:
        return 11.5



## Make It Yours ---------------------------------------------------------------------
## You are now ready to design your own ticketing scheme 
## And modify the code so that the web application works according to your design. 
## ------------------------------------------------------------------------------------
