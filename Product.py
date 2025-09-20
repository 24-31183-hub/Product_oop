class Product:
    inventory = []                         # list to hold products
    product_counter = 1                    # counter for product id
    

    def __init__(self, product_id, name, category, quantity, price, supplier):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.quantity = quantity
        self.price = price
        self.supplier = supplier


    @classmethod
    def add_product(cls, name, category, quantity, price, supplier):
        product_id = cls.product_counter
        cls.product_counter += 1
        new_product = Product(product_id, name, category, quantity, price, supplier)
        cls.inventory.append(new_product)
        print("Product added successfully")

    @classmethod
    def update_product(cls, product_id, quantity=None, price=None): 
        for inventory in cls.inventory:
            if inventory.product_id == product_id:
                if quantity is not None:
                    inventory.quantity = quantity
                if price is not None:
                    inventory.price = price
                print("Product information updates successfully.")


    @classmethod
    def delete_product(cls, product_id):
        for inventory in cls.inventory:
            if inventory.product_id == product_id:
                cls.inventory.remove(inventory)
                print("Product deleted successfully")


class Order:
    orders = [] 

    def __init__(self, order_id, product_id, quantity, customer_info):
        self.order_id = order_id
        self.product_id = product_id
        self.quantity = quantity
        self.customer_info = customer_info


    def place_order(self):
        Order.orders.append(self)
        print("Order placed successfully. Order ID:", self.order_id)

Product.add_product("Laptop", "Electronics", 50, 1000, "Supplier A")
Product.add_product("T-Shirt", "Clothing", 100, 25, "Supplier B")
Product.update_product(1, quantity=45, price=950)
Product.delete_product(2)

order1 = Order(order_id=1, product_id=1, quantity=2, customer_info="John Doe")
print(order1.place_order())

