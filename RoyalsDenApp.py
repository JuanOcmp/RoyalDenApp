#Juan Ocampo
#Royals' Den ordering webapp

# Note: Comments do not use ''' since they tend to show up as text inside the webapp ocassionaly

# Throughout the programming of this webapp, I went through many different libraries
# and possible projects.
# Some of the libraries that I learned about, but arent present in the project are
# pandas for data manipulation, flet/flutter for webapp development, matplotlib for illustrating data
# as well as many more tools that have little impact on this project.
# The main library used was StreamLit for the main display and programming of the webapp
# along with datetime as a minor library to allow for breakfast times.
# StreamLit is a great tool for quick demos, but I found that it is very restrictive on
# what it does and does not allow you to do, and workarounds are very time consuming.
# All of the following code was made by me, with some guidance from a couple video tutorials,
# the main one being: https://www.youtube.com/watch?v=o8p7uQCGD0U&t=2338

# The webapp has a couple missing features from the original plan. Authentication with Entra is
# simple to implement, but pointless without authorization from the Den's management.
# The second feature is website deployment. There are a few ways that I explored: Ngnix, Google Cloud Run,
# Kubernetes, Heroku, Koyeb, and the StreamLit Community Cloud, but they fell really out of scope, and
# it would be better to use something like Cloud Run since it would be more compatible with EMU's accounts and servers.


import streamlit as st 
import datetime as dt

#Header and a little space to make things look better
st.header("The Royals' Den")
st.header("")

#Main tabs to separate the menu categories, made with LaTeX to adjust sizes due to Streamlit constraints
tabMain, tabSide, tabDrink, tabBrekkie = st.tabs([r"$\textsf{\LARGE 🍲 Main }$",
                                                r"$\textsf{\LARGE🍟 Sides }$",
                                                r"$\textsf{\LARGE🥤 Drinks }$",
                                                r"$\textsf{\LARGE🥞 Breakfast }$"]
                                                , width="stretch")

#Gets a tab to modify the webapp layout
with tabMain:
    #Creation of columns to separate main menu items
    colBurgers, colChicken, colOther = st.columns(3)
    
    #Gets the column to add the current content
    with colBurgers:
        st.subheader("Burgers 🍔")
        st.divider()
        #Variables and dictionaries were considered for these specific inputs, but they do not play nice with the Markdown syntax
        #Grabs user input for burger menu item amounts up to 5
        Hambg = st.number_input(r"$\textsf{\normalsize Hamburger - 7.19}$",value=0, max_value=5, min_value=0)
        CheeBurg = st.number_input(r"$\textsf{\normalsize Cheeseburger - 7.59}$",value=0, max_value=5, min_value=0)
        Melt = st.number_input(r"$\textsf{\normalsize Patty Melt - 7.49}$",value=0, max_value=5, min_value=0)
        DoubChee = st.number_input(r"$\textsf{\normalsize Double Cheeseburger - 10.89}$",value=0, max_value=5, min_value=0)
        PlantBurg = st.number_input(r"$\textsf{\normalsize Plant-Based Burger - 7.99}$",value=0, max_value=5, min_value=0)
        BrekkieBurg = st.number_input(r"$\textsf{\normalsize Breakfast Burger - 7.79}$",value=0, max_value=5, min_value=0)

    with colChicken:
        st.subheader("Chicken 🍗")
        st.divider()
        #Grabs the user items from the chicken menu
        ChickSand = st.number_input(r"$\textsf{\normalsize Chicken Sandwich - 6.99}$",value=0, max_value=5, min_value=0)
        ChickNuggs = st.number_input(r"$\textsf{\normalsize Chicken Nuggets - 5.99}$",value=0, max_value=5, min_value=0)
        ChickWraps = st.number_input(r"$\textsf{\normalsize Chicken Wraps - 7.25}$",value=0, max_value=5, min_value=0)
        ChickQues = st.number_input(r"$\textsf{\normalsize Chicken Quesadilla - 6.49}$",value=0, max_value=5, min_value=0)
        
    with colOther:
        st.subheader("Other Eats 🥗")
        st.divider()
        #Grabs the user items from the "Other Eats" menu
        CheeQues = st.number_input(r"$\textsf{\normalsize Cheese Quesadilla - 5.19}$",value=0, max_value=5, min_value=0)
        Subs = st.number_input(r"$\textsf{\normalsize Deli Subs - 5.89}$",value=0, max_value=5, min_value=0)
        SmallSal = st.number_input(r"$\textsf{\normalsize Side Salad - 4.25}$",value=0, max_value=5, min_value=0)
        MediumSal = st.number_input(r"$\textsf{\normalsize Medium Salad - 4.49}$",value=0, max_value=5, min_value=0)
        LargeSal = st.number_input(r"$\textsf{\normalsize Large Salad - 7.65}$",value=0, max_value=5, min_value=0)

#Creates the content for the sides tab
with tabSide:
    st.subheader("Sides 🍟")
    st.divider()
    cols1, cols2 = st.columns(2)

    #This tab is divided into two in order to get more room on the website
    with cols1:
        #Grabs the user items from the ides menu
        WafFries = st.number_input(r"$\textsf{\normalsize Waffle Fries - 2.99}$",value=0, max_value=5, min_value=0)
        SweetFries = st.number_input(r"$\textsf{\normalsize Sweet Potato Fries - 2.99}$",value=0, max_value=5, min_value=0)
        OnionRing = st.number_input(r"$\textsf{\normalsize Onion Rings - 4.09}$",value=0, max_value=5, min_value=0)
        CheeStick = st.number_input(r"$\textsf{\normalsize Cheese Sticks - 2.99}$",value=0, max_value=5, min_value=0)

    with cols2:
        #Grabs more of the user items from the sides menu
        Taters = st.number_input(r"$\textsf{\normalsize Tater Tots - 2.79}$",value=0, max_value=5, min_value=0)
        Saus = st.number_input(r"$\textsf{\normalsize Sausage - 2.69}$",value=0, max_value=5, min_value=0)
        Bac = st.number_input(r"$\textsf{\normalsize Bacon - 2.69}$",value=0, max_value=5, min_value=0)
        VegSaus = st.number_input(r"$\textsf{\normalsize Veggie Sausage - 2.69}$",value=0, max_value=5, min_value=0)

#Time variable is created to grab the current time
Time = dt.datetime.now()
maxBrekkie = 0      #Disables breakfast items by default
with tabBrekkie:
    
    #Compares current time to the breakfast times at the Den
    if Time.hour > 10 and Time.hour < 14:
        maxBrekkie = 5      #Enables up to 5 breakfast items
    if maxBrekkie == 0:
        #If the user tries to order when the breakfast menu is unavailable, the subheader will try to inform them of why
        st.subheader("Breakfast is not available at this hour")
    colBrekkie, colSandies = st.columns(2)

    with colBrekkie:
        st.subheader("Breakfast 🍳")
        #Reminder of breakfast times
        st.text("*Only from 10am to 2pm")
        st.divider()
        #Grabs the user items from the Breakfast menu
        BrekkieWrap = st.number_input(r"$\textsf{\normalsize Breakfast Wrap - 7.99}$",value=0, max_value=maxBrekkie, min_value=0)
        FrenToast = st.number_input(r"$\textsf{\normalsize French Toast Sticks - 4.99}$",value=0, max_value=maxBrekkie, min_value=0)
        AvoToast = st.number_input(r"$\textsf{\normalsize Avocado Toast - 3.99}$",value=0, max_value=maxBrekkie, min_value=0)

    with colSandies:
        st.subheader("Sandwiches 🥪")
        st.text("*Only from 10am to 2pm")
        st.divider()
        #Grabs the user items from the sandwiches menu
        SandEgg = st.number_input(r"$\textsf{\normalsize Egg - 3.79}$",value=0, max_value=maxBrekkie, min_value=0)
        SandEggChee = st.number_input(r"$\textsf{\normalsize Egg \& Cheese - 4.51}$",value=0, max_value=maxBrekkie, min_value=0)
        SandBacEggChee = st.number_input(r"$\textsf{\normalsize Bacon Egg \& Cheese - 5.09}$",value=0, max_value=maxBrekkie, min_value=0)

with tabDrink:
    st.subheader("Drinks 🥤")
    st.divider()

    #Also divided to keep a condensed menu
    cold1, cold2 = st.columns(2)

    with cold1:
        #Grabs the user items from the drinks menu
        Botld = st.number_input(r"$\textsf{\normalsize 20oz Bottled - 2.59}$",value=0, max_value=5, min_value=0)
        Fount = st.number_input(r"$\textsf{\normalsize Fountain Drink - 2.19}$",value=0, max_value=5, min_value=0)
        Strbtl = st.number_input(r"$\textsf{\normalsize Starbucks Bottles - 3.99}$",value=0, max_value=5, min_value=0)
        Gtrd = st.number_input(r"$\textsf{\normalsize Gatorade - 3.59}$",value=0, max_value=5, min_value=0)
        GtrdWtr = st.number_input(r"$\textsf{\normalsize Gatorade Water 1 Liter - 3.49}$",value=0, max_value=5, min_value=0)
    with cold2:
        #Grabs more of the user items from the drinks menu
        Mlk = st.number_input(r"$\textsf{\normalsize Milk Half Pint - 1.69}$",value=0, max_value=5, min_value=0)
        MsclMilk = st.number_input(r"$\textsf{\normalsize Muscle Milk - 5.19}$",value=0, max_value=5, min_value=0)
        Juice = st.number_input(r"$\textsf{\normalsize Juice Bottles - 3.59}$",value=0, max_value=5, min_value=0)
        YooHoo = st.number_input(r"$\textsf{\normalsize YooHoo - 3.59}$",value=0, max_value=5, min_value=0)

#Note: these are commented out dictionaries made during testing for the subtotal menu

#priceMenu = {Hambg : 7.19, CheeBurg : 7.59, Melt : 7.49, DoubChee : 10.89, PlantBurg : 7.99, BrekkieBurg : 7.79,                                #Burgers
#            ChickSand : 6.99, ChickNuggs : 5.99, ChickWraps : 7.25, ChickQues : 6.49,                                                           #Chicken
#            CheeQues : 5.19, Subs : 5.89, SmallSal : 4.25, MediumSal : 4.49, LargeSal : 7.65,                                                   #Other eats
#            WafFries : 2.99, SweetFries : 2.99, OnionRing: 4.09, CheeStick : 2.99, Taters : 2.79, Saus : 2.69, Bac : 2.69, VegSaus : 2.69,      #Sides
#            BrekkieWrap : 7.99, FrenToast : 4.99, AvoToast : 3.99, SandEgg : 3.79, SandEggChee : 4.51, SandBacEggChee : 5.09,                   #Breakfast
#            Botld : 2.59, Fount : 2.19, Strbtl : 3.99, Gtrd : 3.59, GtrdWtr : 3.49, Mlk : 1.69, MsclMilk : 5.19, Juice : 3.59, YooHoo : 3.59    #Drinks
#}

#nameMenu = {Hambg : "Hamburger", CheeBurg : "Cheeseburger", Melt : "Patty Melt", DoubChee : "Double Cheeseburger", PlantBurg :"Plant-Based Burger", BrekkieBurg : "Breakfast Burger",
#            ChickSand : "Chicken Sandwich", ChickNuggs :"Chicken Nuggets", ChickWraps : "Chicken Wraps", ChickQues : "Chicken Quesadilla",                                                           
#            CheeQues : "Cheese Quesadilla", Subs : "Deli Subs", SmallSal : "Small Salad", MediumSal : "Medium Salad", LargeSal : "Large Salad",                                                   
#            WafFries : "Waffle Fries", SweetFries : "Sweet Potato Fries", OnionRing: "Onion Rings", CheeStick : "Cheese Sticks", Taters : "Tater Tots", Saus : "Sausage", Bac : "Bacon", VegSaus : "Veggie Sausage",               
#            BrekkieWrap : "Breakfast Wrap", FrenToast : "French Toast Sticks", AvoToast : "Avocado Toast", SandEgg : "Egg Sandwich", SandEggChee : "Egg & Cheese Sandwich", SandBacEggChee : "Egg, Cheese & Bacon Sandwich",                   
#            Botld : "Bottled Drink", Fount : "Fountain Drink", Strbtl : "Starbucks Bottle", Gtrd : "Gatorade", GtrdWtr : "Gatorade Water", Mlk : "Milk", MsclMilk : "Muscle Milk", Juice : "Juice Bottle", YooHoo : "YooHoo"    
#}

#Dictionary with names and prices for items
varsMenu = {"Hamburger" : 7.19, "Cheeseburger" : 7.59, "Patty Melt" : 7.49, "Double Cheeseburger" : 10.89, "Plant-Based Burger" : 7.99, "Breakfast Burger" : 7.79,                                                  #Burgers
            "Chicken Sandwich" : 6.99, "Chicken Nuggets" : 5.99, "Chicken Wraps" : 7.25, "Chicken Quesadilla" : 6.49,                                                                                               #Chicken
            "Cheese Quesadilla" : 5.19, "Deli Subs" : 5.89, "Small Salad" : 4.25, "Medium Salad" : 4.49, "Large Salad" : 7.65,                                                                                      #Other eats
            "Waffle Fries" : 2.99, "Sweet Potato Fries" : 2.99, "Onion Rings": 4.09, "Cheese Sticks" : 2.99, "Tater Tots" : 2.79, "Sausage" : 2.69, "Bacon" : 2.69, "Veggie Sausage" : 2.69,                        #Sides
            "Breakfast Wrap" : 7.99, "French Toast Sticks" : 4.99, "Avocado Toast" : 3.99, "Egg Sandwich" : 3.79, "Egg & Cheese Sandwich" : 4.51, "Egg, Cheese & Bacon Sandwich" : 5.09,                            #Breakfast
            "Bottled Drink" : 2.59, "Fountain Drink" : 2.19, "Starbucks Bottle" : 3.99, "Gatorade" : 3.59, "Gatorade Water" : 3.49, "Milk" : 1.69, "Muscle Milk" : 5.19, "Juice Bottle" : 3.59, "YooHoo" : 3.59     #Drinks
}

#Second dictionary with names and amounts of the user's orders
amountMenu = {"Hamburger" : Hambg, "Cheeseburger": CheeBurg, "Patty Melt" : Melt, "Double Cheeseburger" : DoubChee, "Plant-Based Burger" : PlantBurg, "Breakfast Burger" : BrekkieBurg,
            "Chicken Sandwich" : ChickSand, "Chicken Nuggets" : ChickNuggs, "Chicken Wraps" : ChickWraps, "Chicken Quesadilla" : ChickQues,                                                           
            "Cheese Quesadilla" : CheeQues, "Deli Subs" : Subs, "Small Salad" : SmallSal, "Medium Salad" : MediumSal, "Large Salad" : LargeSal,                                                   
            "Waffle Fries" : WafFries, "Sweet Potato Fries" : SweetFries, "Onion Rings" : OnionRing, "Cheese Sticks" : CheeStick, "Tater Tots" : Taters, "Sausage" : Saus, "Bacon" : Bac, "Veggie Sausage" : VegSaus,               
            "Breakfast Wrap" : BrekkieWrap, "French Toast Sticks" : FrenToast, "Avocado Toast" : AvoToast, "Egg Sandwich" : SandEgg, "Egg & Cheese Sandwich" : SandEggChee, "Egg, Cheese & Bacon Sandwich" : SandBacEggChee,                   
            "Bottled Drink" : Botld, "Fountain Drink" : Fount, "Starbucks Bottle" : Strbtl, "Gatorade" : Gtrd, "Gatorade Water" : GtrdWtr, "Milk" : Mlk, "Muscle Milk" : MsclMilk, "Juice Bottle" : Juice, "YooHoo" : YooHoo    
}

subtotal = {}   #Empty dictionary
price = 0.00    #Default price for display purposes
st.sidebar.title("Current Order:")  #creates a sidebar with a title for the total pricing

#Loop for the dictionaries to grab and process total order items and pricing
#Due to one of the quirks of Streamlit, user input re-runs the code, so this loop will run whenever the user adds or removes items
for order in varsMenu.keys():
    if amountMenu[order] != 0:
        subtotal.update({str(amountMenu[order]) + " " + order : (varsMenu[order] * amountMenu[order])})     #Updates subtotal dictionary with the current order
        st.sidebar.write(amountMenu[order], " - " + order)  #Adds current items to the sidebar
st.sidebar.divider()
st.sidebar.subheader("Total:")

#This loop grabs the subtotal and adds both the 5% sales tax and the 7% food tax from Virginia and displays it cleanly
for food in subtotal.keys():
    price = price + (subtotal[food])
finalPrice = "$" + str(round(price*1.123,2))
st.sidebar.write(finalPrice)

#If statement that adds a button and shows balloons. This will be replaced with better handling on the physical Den's side, so it falls out of the scope of the current program
if st.sidebar.button("Complete Order"):
    st.toast("Order Complete! " + finalPrice)
    st.balloons()
#print(subtotal)        #Print command of the subtotal for debugging
