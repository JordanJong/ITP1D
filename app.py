import streamlit as st 
## The logic for the calculation is stored in functions in mylibrary.py 
import mylibrary
import time

## User Interface ---------------------------------------------------------------------
## This file shows you streamlit code for two parts.
## Data Entry - how to make widgets to get the user inputs. 
## Calculation - how to get the result from the user inputs. 
## ------------------------------------------------------------------------------------


## Data Entry -------------------------------------------------------------------------
## Shows you the code to 
## 1) write a text on the screen
## 2) obtain a number input from the user using a box
## 3) obtain a number input from the user using a slider
## 4) allow user to select one out of several choices using a radio button
## The key attribute enables you to retrieve the data entered for that widget from st.session_state 
## ------------------------------------------------------------------------------------


st.write("Tales of Lanfang Tickets")

ticket_info = {":material/people: Adult Ticket": "$10 per ticket",
               ":material/child_care: Child Ticket": "$5 per ticket",
                ":material/headphones: Audio Guide Rental": "$3 per item",
}

st.table(ticket_info)

st.divider()

st.write("Current Promotions")

discount_info = {":material/devices: Off-Peak Discount": "10% discount on off-peak tickets",
                 ":material/inventory: Group Discount": "Bundle price of $20 for 2 peak adult tickets and 1 peak child ticket and $18 for off peak tickets",
                 ":material/money: Bundle Price": "One adult ticket with one audio guide available for only $11.50!",
            }

st.sidebar.table(discount_info)

st.number_input("Number of adults", min_value=0, max_value=10, step=1, key="adults") 
st.number_input("Number of children", min_value=0, max_value=10, step=1, key="children")
st.slider("How many audio guides do you want to rent? (Maximum 3)", min_value=0, max_value=3, step=1, key="rental")

## Code is written here to show you how a radio button works
ticket_type = st.radio( 
    label = "Type of Ticket",
    options = ["Peak", "Off-Peak"]
)
st.write("Ticket Type Selected: ", ticket_type)


## Calculation -------------------------------------------------------------------------
## Shows you the code to 
## 1) declare a button and detect if it is clicked through the if-statement 
## 2) obtain the user's inputs from the respective widgets using st.session_state 
## 3) call the functions in mylibrary.py to get the result
## 4) display the outcome in a streamlit table using a python dictionary 
## ------------------------------------------------------------------------------------ 
display_discount = "No Discount Applied"

if st.button('Get Total'):
    if st.session_state.adults == 0 and st.session_state.children == 0:
        st.warning("Please key in at least 1 adult or child ticket!")
    else:
        with st.status("Calculating Your Total ...", expanded=False) as status:
            time.sleep(1)
        adults = st.session_state.adults
        children = st.session_state.children 
        rental = st.session_state.rental 
        adults_price, children_price = mylibrary.calculate_total(adults,children)
        guides_cost = mylibrary.audio_guides(st.session_state.rental)

        base_price = adults_price + children_price + guides_cost

        discount_functions = [
            mylibrary.group_discount,
            mylibrary.bundle_price,
            mylibrary.off_peak_discount,
        ]

        applied_discounts = []

        best_price = base_price
        display_discount = "No Discount Applied"

        for functions in discount_functions:
            total_price, message, applied = functions(
                adults, children, rental, ticket_type, base_price
            )
            if applied and total_price < best_price:
                best_price = total_price
                display_discount = message
        if display_discount != "No Discount Applied":
            st.toast(f"Best Discount Applied: {display_discount}")

        data = {"Total Price for Adults": adults_price,
                "Total Price for Children": children_price, 
                "ticket type": ticket_type,
                "audio guides cost": guides_cost,
                "Discount": display_discount,
                "Total you have to pay": best_price

                }
        

        st.table(data)
        status.update(label="Done! Please see your total below.", state="complete")
else:
    st.write('Please Key In The Quantity')