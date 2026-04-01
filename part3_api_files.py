#--- Task 1 — File Read & Write Basics ---

# #writing initial notes to file
with open("python_notes.txt", "w", encoding="utf-8") as f:
    f.write("Topic 1: Variables store data. Python is dynamically typed.\n")
    f.write("Topic 2: Lists are ordered and mutable.\n")
    f.write("Topic 3: Dictionaries store key-value pairs.\n")
    f.write("Topic 4: Loops automate repetitive tasks.\n")
    f.write("Topic 5: Exception handling prevents crashes.\n")
print("File written successfully.")

#appending extra lines
with open("python_notes.txt", "a", encoding="utf-8") as f:
    f.write("Topic 6: Functions help reuse code.\n")
    f.write("Topic 7: Python supports multiple libraries.\n")
print("Lines appended.")

#reading file and printing line by line
print("\n--- File content ---")
with open("python_notes.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

#printing with numbers
count=0
for i, line in enumerate(lines, 1):
    print(f"{i}. {line.strip()}")
    count+=1
print("\nTotal lines:", count)

#seraching keyword
keyword = input("\nEnter Keyword top serach: ").lower()
found = False

for line in lines:
    if keyword in line.lower():
        print(line.strip())
        found=True
if not found:
    print("No matching lines found.")

# --- Task 2 — API Integration ---
import requests
# fetching products

url = "https://dummyjson.com/products?limit=20"
try:
    response = requests.get(url, timeout=5)
    data = response.json()
except requests.exceptions.ConnectionError:
    print("connection Failed. please check your internet connection.")
except requests.exceptions.Timeout:
    print("request timed out.try again later.")
except Exception as e:
    print("Error:", e)
products = data["products"]

print("\n---Product List---")
print("ID | Title | Category | Price | Rating")

for product in products:
    print( product["id"], "|",  product["title"], "|",  product["category"], "| $",  product["price"], "|",  product["rating"])

# filtering and sorting

filtered=[]
 #filter rating>=4.5
for product in products:
    if product["rating"]>=4.5:
        filtered.append( product)
#sort by price(descending)

filtered.sort(key=lambda x:x["price"], reverse=True)
print("\n --- High Rated Products ---")

for  product in filtered:
     print( product["title"], "- $",  product["price"], "- Rating:",  product["rating"])

#searching by category

url2 = "https://dummyjson.com/products/category/laptops"
try:
    response2=requests.get(url2, timeout=5)
    data2=response2.json()
except requests.exceptions.ConnectionError:
    print("Connection failed. Please check your internet.")

except requests.exceptions.Timeout:
    print("Request timed out. Try again later.")

except Exception as error:
    print("Error:", error)
print("\n ---Laptops--- ")
for p in data2["products"]:
    print(p["title"], "-$", p["price"])

#post requests
new_product = {
    "title": "My Custom Product",
    "price": 999,
    "category": "electronics",
    "description": "A product I created via API"
}

post_url = "https://dummyjson.com/products/add"

response3= requests.post(post_url, json=new_product)
print("\n--- POST response ---")
print(response3.json())


#simple safe divide function

def safe_divide(a,b):
    try:
        return a/b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Invalid input types"

#testing
print(safe_divide(10,2))
print(safe_divide(10,0))
print(safe_divide("ten",2))

# partb safe file reader
def read_file_safe(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f :
            return f.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    finally:
        print("File operation attempt complete.")

#testing
print(read_file_safe("python_notes.txt"))
print(read_file_safe("ghost_file.txt"))

#part d-input validation loop
while True:
    user_input = input("\nEnter product ID (1–100) or 'quit': ")

    if user_input.lower() == "quit":
        break

    # checking if number
    if not user_input.isdigit():
        print("Please enter a valid number")
        continue

    product_id = int(user_input)

    # checking range
    if product_id < 1 or product_id > 100:
        print("Enter ID between 1 and 100")
        continue

    try:
        url = f"https://dummyjson.com/products/{product_id}"
        response = requests.get(url, timeout=5)

        if response.status_code == 404:
            print("Product not found.")
        elif response.status_code == 200:
            data = response.json()
            print(data["title"], "- $", data["price"])

    except requests.exceptions.ConnectionError:
        print("Connection failed. Please check your internet.")

    except requests.exceptions.Timeout:
        print("Request timed out. Try again later.")

    except Exception as e:
        print("Error:", e)

# --- task4 - Logging to file----
import requests
from datetime import datetime

#function to write logs
def log_error(place, error_type, message):
    with open("error_log.txt", "a", encoding="utf-8") as f:
        time= datetime.now()
        f.write(f"[{time}] ERROR in {place}: {error_type} - {message}\n")

#Trigger connection error
try:
    bad_url = "https://this-host-does-not-exist-xyz.com/api"
    requests.get(bad_url, timeout=5)
except requests.exceptions.ConnectionError as a :
    print("Connection error occurred")
    log_error("fetch_products", "ConnectionError", str(a))

#Trigger HTTP Error

try:
    url = "https://dummyjson.com/products/999"
    response= requests.get(url, timeout=5)

    if response.status_code !=200:
        print("Product not found")
        log_error("lookup_product", "HTTPError", f"{response.status_code} not found for product ID 999")
except Exception as a :
    log_error("lookup_product", "Exception", str(a))


#show log file content

print("\n--- Error Log ----")
with open("error_log.txt", "r", encoding="utf-8") as f:
    print(f.read())