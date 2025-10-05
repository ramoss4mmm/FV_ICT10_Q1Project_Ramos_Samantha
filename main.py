from pyscript import document, display

#this is a string
restaurant_name = "The Coffee House" 
owner_name = "Samantha Ramos"
menu1 = "MENU"

product_name = ["Matcha Latte", "Latte", "Americano", "Espresso", "Frappe", "Cookie"] #products in a list
menu_price   = ["₱ 200", "₱ 170", "₱ 160", "₱ 120", "₱ 160", "₱ 120"] #prices in a list

#this is an integer
year_established = 2025

#this is a floating-point
tax_rate = 0.12 

#this is a list
business_hours = ["9:00am ", " 9:00pm"] #shows the business hours
common_allergens = {"Milk", "Soy", "Nuts"} #states the common allergens

#this is a boolean which shows if a delivery is true
has_delivered = True

#display

#div1
document.getElementById("restoName").textContent = restaurant_name
document.getElementById("ownerName").textContent = owner_name
document.getElementById("yearFounded").textContent = year_established

#div2
#this displays the heading by getting its value 
document.getElementById("menu").textContent = menu1

#this displays the menu items and prices from the list in the table
document.getElementById("item1").textContent = product_name[0]
document.getElementById("price1").textContent = menu_price[0]

document.getElementById("item2").textContent = product_name[1]
document.getElementById("price2").textContent = menu_price[1]

document.getElementById("item3").textContent = product_name[2]
document.getElementById("price3").textContent = menu_price[2]

document.getElementById("item4").textContent = product_name[3]
document.getElementById("price4").textContent = menu_price[3]

document.getElementById("item5").textContent = product_name[4]
document.getElementById("price5").textContent = menu_price[4]

document.getElementById("item6").textContent = product_name[5]
document.getElementById("price6").textContent = menu_price[5]

#div3
display(f"Open Hours: {business_hours[0]} - {business_hours[1]}", target="openhours")