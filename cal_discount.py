"""
-- Create a function named calculate_discount(price, discount_percent) 
that calculates the final price after applying a discount. The function 
should take the original price (price) and the discount percentage 
(discount_percent) as parameters. If the discount is 20% or higher, 
apply the discount; otherwise, return the original price.

-- Using the calculate_discount function, prompt the user to enter 
the original price of an item and the discount percentage. Print 
the final price after applying the discount, or if no discount was 
applied, print the original price.

"""
price = int(input("Enter price: "))
discount_percent = int(input("Enter discount_percent: "))

def calculate_discount(price, discount_percent): # type: ignore
  if (discount_percent) >= 20:
    discount_price = price * (discount_percent / 100)
    price = price - discount_price
  return f'original price is: {price}'
print(calculate_discount(price, discount_percent))