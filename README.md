# Product Explorer & Error Logger

## Features

### 1. File Handling
- Writes basic Python notes into a text file
- Appends additional lines to the same file
- Reads and displays file content with line numbers
- Searches for a keyword inside the file

### 2. API Integration
- Fetches product data from DummyJSON API
- Displays product details like ID, title, category, price, and rating
- Filters products based on rating
- Sorts products by price
- Fetches products by category (laptops)
- Sends a POST request to simulate adding a product

### 3. Exception Handling
- Handles division errors using a safe divide function
- Reads files safely without crashing if file is missing
- Wraps API calls using try-except blocks
- Handles:
  - Connection errors
  - Timeout errors
  - Unexpected errors

### 4. Logging System
- Logs errors into a file (error_log.txt)
- Each log contains:
  - Timestamp
  - Error type
  - Message
- Handles both:
  - Connection errors (network issues)
  - HTTP errors (like 404 not found)


## Concepts Used
- File handling (read, write, append)
- Exception handling (try-except-finally)
- API requests using requests library
- JSON parsing
- Loops and conditions
- Basic logging system using files

## How to Run
1. Install required library:
2. Run the python file: