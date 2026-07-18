#encapulation 
# Let's assume we have a Telephone class
class Addidas:
    def __init__(self):
        # define the standard price of the shoe -> private attribute
        self.__price = 200
    def sell(self):
        # print('Selling price is: ${}'.format(self.__price))
        print(f'Selling price is: £{self.__price}')
    # setter this sets a price
    def set_price(self, new_price):
        # check if the price is negative
        if new_price <= 0:
            print('Price must be POSITIVE.')
        else:
            self.__price = new_price
    # getter
    def get_price(self):
        return self.__price

# create a shoe object
phone = Addidas()
# phone.__price
phone.sell()

phone.set_price(100)
price = phone.get_price()
print('New Price is : £',price, ': so you get a discount :)')
phone.sell()  # 100