import csv
import random
import re
from datetime import datetime

ADMIN_PASSWORD = "nex123"


# ================= EXERCISE 1: CUSTOM EXCEPTION (Day 30) =================
# Done for you! Custom error class inherits from Exception. Do NOT delete 'pass'.
class OutOfStockError(Exception):
    pass


# ================= EXERCISE 2: PRODUCT CLASS (Day 19-23 OOP) =================
class Product:
    def __init__ (self,pid,name,tag,price,stock,about,image=""):
        self.pid = int(pid)
        self.name = name
        self.tag = tag
        self.price = float(price)
        self.__stock = int(stock)  
        self.about = about
        self.image = image


    # Write 1 line: return self.__stock
    def get_stock(self):
        return self.__stock

    # Write 1 line: self.__stock = int(qty)
    def set_stock(self, qty):
        self.__stock = int(qty)

    # Write these 3 lines:
    # 1. if qty > self.__stock:
    # 2.     raise OutOfStockError(f"Only {self.__stock} left for {self.name}!")
    # 3. self.__stock -= qty
    def reduce_stock(self, qty):
        if qty > self.stock:
            raise OutOfStockError(f"Only {self.__stock} left for {self.name}!")
        self.__stock -= qty


# ================= EXERCISE 3: CSV FILE HANDLING (Day 16 & 18) =================
# Save all products into "products.csv":
# 1. with open("products.csv", "w", newline="") as f:
# 2.     for p in products:
# 3.         csv.writer(f).writerow([p.pid, p.name, p.tag, p.price, p.get_stock(), p.about, p.image])
def save_products(products):
    with open("product.csv", "w", newline="") as f:
        for p in products:
            csv.writer(f).writerow([p.pid, p.name, p.tag, p.price, p.get_stock(), p.about, p.image])



# Load all products from "products.csv" (or create 3 default items if file is missing):
# 1. products = []
# 2. try:
# 3.     with open("products.csv", "r") as f:
# 4.         for r in csv.reader(f):
# 5.             if len(r) == 6: r.append("")
# 6.             products.append(Product(r[0], r[1], r[2], r[3], r[4], r[5], r[6]))
# 7. except FileNotFoundError:
# 8.     products.append(Product(101, "Studio Headphones", "Audio", 2499, 5, "Wireless noise-canceling headphones"))
# 9.     products.append(Product(102, "Pulse Watch", "Wearable", 3999, 4, "AMOLED fitness tracking smartwatch"))
# 10.    products.append(Product(103, "KeyPro 65", "Tech", 4500, 3, "Compact tactile mechanical keyboard"))
# 11.    save_products(products)
# 12. return products
def load_products():
    products = []
    try:
        with open("products.csv", "r") as f:
            for r in csv.reader(f):
                if len(r) == 6: r.append("")
                products.append(products(r[0], r[1], r[2], r[3], r[4], r[5], r[6]))
    except FileNotFoundError:
        products.append(Product(101, "Studio Headphones", "Audio", 2499, 5, "Wireless noise-canceling headphones"))
        products.append(Product(102, "Pulse Watch", "Wearable", 3999, 4, "AMOLED fitness tracking smartwatch"))
        products.append(Product(103, "KeyPro 65", "Tech", 4500, 3, "Compact tactile mechanical keyboard"))
        save_products(products)
    return products


# Helper given to you (saves uploaded/camera photo bytes as PNG)
def save_image(photo, pid):
    path = f"product_{pid}.png"
    with open(path, "wb") as f:
        f.write(photo.getbuffer())
    return path


# Delete one product by ID and save updated CSV:
# 1. products.remove(binary_search(products, pid))
# 2. save_products(products)
def delete_product(products, pid):
    products.remove(binary_search(products, pid))
    save_products(products)


# ================= EXERCISE 4: SEARCHING DSA (Day 10 & Day 25) =================
# Return all products where 'word' is inside name OR tag (ignore uppercase/lowercase):
# Write 1 line (List Comprehension):
# return [p for p in products if word.lower() in p.name.lower() or word.lower() in p.tag.lower()]
def linear_search(products, word):
    return [p for p in products if word.lower() in p.name.lower() or word.lower() in p.tag.lower()]


# Fast Binary Search by product ID:
# 1. low, high = 0, len(products) - 1
# 2. while low <= high:
# 3.     mid = (low + high) // 2
# 4.     if products[mid].pid == target_id: return products[mid]
# 5.     elif products[mid].pid < target_id: low = mid + 1
# 6.     else: high = mid - 1
# 7. return None
def binary_search(products, target_id):
    low, high = 0, len(products) - 1
    while low <= high:
        mid = (low + high) // 2
        if products[mid].pid == target_id: return products[mid]
        elif products[mid].pid < target_id: low = mid + 1
        else: high = mid - 1
    return None


# ================= EXERCISE 5: QUICK SORT BY PRICE (Day 31) =================
# Place pivot (last item's price) in its correct sorted spot:
# 1. pivot = arr[high].price
# 2. i = low - 1
# 3. for j in range(low, high):
# 4.     if arr[j].price <= pivot:
# 5.         i += 1
# 6.         arr[i], arr[j] = arr[j], arr[i]
# 7. arr[i + 1], arr[high] = arr[high], arr[i + 1]
# 8. return i + 1
def partition(arr, low, high):
    pivot = arr[high].price
    i = low - 1
    for j in range(low, high):
        if arr[j].price <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]


# Recursive Quick Sort:
# 1. if low < high:
# 2.     p = partition(arr, low, high)
# 3.     quick_sort(arr, low, p - 1)
# 4.     quick_sort(arr, p + 1, high)
def quick_sort(arr, low, high):
  if low < high:
    p = partition(arr, low, high)
    quick_sort(arr, low, p - 1)
  quick_sort(arr, p + 1, high)


# ================= EXERCISE 6: CART WITH STACK UNDO/REDO (Day 17 & 22) =================
class Cart:
    # Write 2 lines:
    # 1. self.items = []
    # 2. self.undone = []
    def __init__(self):
        self.items = []
        self.undone = []


    # Write 1 line: return self.items.count(product)
    def qty(self, product):
        return self.item.count(product)

    # Write 4 lines:
    # 1. if self.qty(product) + 1 > product.get_stock():
    # 2.     raise OutOfStockError(f"Stock limit reached! Only {product.get_stock()} available.")
    # 3. self.items.append(product)
    # 4. self.undone = []
    def add(self, product):
        if self.qty(product) + 1 > product.get_stock():
            raise OutOfStockError(f"Stock limit reached! only {product.get_stock()} available.")
        self.items.append(product)
        self.undone = []

    # Write 2 lines:
    # 1. if self.items:
    # 2.     self.undone.append(self.items.pop())
    def undo(self):
        if self.items:
            self.undone.append(self.items.pop())

    # Write 2 lines:
    # 1. if self.undone:
    # 2.     self.items.append(self.undone.pop())
    def redo(self):
        if self.undone:
            self.items.append(self.undone.pop())

    # Write 4 lines:
    # 1. total = 0
    # 2. for p in self.items:
    # 3.     total += p.price
    # 4. return total
    def total_price(self):
      total = 0
      for p in self.items:
        total += p.price
      return total

    # Write 2 lines:
    # 1. self.items = []
    # 2. self.undone = []
    def clear(self):
        self.items = []
        self.undone = []


# ================= EXERCISE 7: REGEX VALIDATION (Day 28) =================
# Check Name, Email, and 10-digit Phone:
# 1. if name.strip() == "": return False, "Please enter your name."
# 2. if not re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email.strip()): return False, "Please enter a valid email address."
# 3. if not re.match(r"^[0-9]{10}$", phone.strip()): return False, "Phone number must be exactly 10 digits."
# 4. return True, "Valid"
def validate_customer(name, email, phone):
    if name.strip() == "": return False, "Please enter your name."
    if not re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email.strip()): return False, "Please enter a valid email address."
    if not re.match(r"^[0-9]{10}$", phone.strip()): return False, "Phone number must be exactly 10 digits."
    return True, "Valid"


# ================= EXERCISE 8: CHECKOUT & ORDER HISTORY (Day 18, 25, 27) =================
# Reduce stock, build order dict, save to "orders.csv", and clear cart:
# 1. names = []
# 2. for p in products:
# 3.     if cart.qty(p) > 0:
# 4.         p.reduce_stock(cart.qty(p))
# 5.         names.append(f"{p.name} x{cart.qty(p)}")
# 6. Build dict 'order' with keys in this exact order:
#    "order_id": "ORD-" + str(random.randint(1000, 9999))
#    "date": datetime.now().strftime("%d-%b-%Y %I:%M %p")
#    "name": name, "email": email, "phone": phone, "payment": payment
#    "items": ", ".join(names), "total": cart.total_price()
# 7. save_products(products)
# 8. with open("orders.csv", "a", newline="") as f:
# 9.     csv.writer(f).writerow(list(order.values()))
# 10. cart.clear()
# 11. return order
def place_order(name, email, phone, payment, cart, products):
    names = []
    for p in products:
        if cart.qty(p) > 0:
            p.reduce_stock(cart.qty(p))
            names.append(f"{p.name} x{cart.qty(p)}")
    order ={"order_id": "ORD-" + str(random.randint(1000, 9999)),
            "date": datetime.now().strftime("%d-%b-%Y %I:%M %p"),
            "name": name, "email": email, "phone": phone, "payment": payment,
            "items": ", ".join(names), "total": cart.total_price()}
    save_products(products)
    with open("orders.csv", "a", newline="") as f:
     csv.writer(f).writerow(list(order.values()))
     cart.clear()
     return order
   
    

    


# Read all orders from "orders.csv" (newest first):
# 1. orders = []
# 2. try:
# 3.     with open("orders.csv", "r") as f:
# 4.         for r in csv.reader(f):
# 5.             if len(r) == 7: r.insert(5, "Cash on Delivery")
# 6.             orders.append({"order_id": r[0], "date": r[1], "name": r[2], "email": r[3],
#                               "phone": r[4], "payment": r[5], "items": r[6], "total": r[7]})
# 7. except FileNotFoundError:
# 8.     pass
# 9. return orders[::-1]
def load_orders():
    orders = []
    try:
        with open("orders.csv", "r") as f:
           for r in csv.reader(f):
             if len(r) == 7: r.insert(5, "Cash on Delivery")
             orders.append({"order_id": r[0], "date": r[1], "name": r[2], "email": r[3],
                             "phone": r[4], "payment": r[5], "items": r[6], "total": r[7]})
    except FileNotFoundError:
     pass
    return orders[::-1]
