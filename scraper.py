"""
Simple Web Scraper + API Integration
Scrapes book data and adds currency conversion
"""

import requests
from bs4 import BeautifulSoup
import json
import csv
 


#BLOCK 2: WEB SCRAPING FUNCTION

def scrape_books():
    """Scrape book information from books.toscrape.com"""
    print("📚 Scraping books from books.toscrape.com...")
     #The URL we want to scrape
    url = "http://books.toscrape.com/"
    
    try:
        # Step 1: Download the webpage
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        # Step 2: Parse the HTML content using BeautifulSoup
        soup = BeautifulSoup(response.content, 'html.parser')
        # Step 3: Create an empty list to store book data
        books = []

        # Step 4: Find all book elements on the page (limit to first 10)
        book_items = soup.find_all('article', class_='product_pod')[:10]  # Get first 10 books


         # Step 5: Loop through each book and extract data
        for book in book_items:
             # Extract the book title
            title = book.find('h3').find('a')['title']
             # Extract the book price
            price = book.find('p', class_='price_color').text

            # Add the book to our list
            books.append({'title': title, 'price': price})
        
        # Print success message
        print(f"✅ Successfully scraped {len(books)} books")
        return books
        
    except Exception as e:
        # If something goes wrong (no internet, website down, etc.)
        print(f"❌ Error scraping: {e}")
        print("⚠️  Using sample data instead...")
        
        # Return fallback sample data
        return [
            {'title': 'A Light in the Attic', 'price': '£51.77'},
            {'title': 'Tipping the Velvet', 'price': '£53.74'},
            {'title': 'Soumission', 'price': '£50.10'}
        ]


# ============================================================================
# BLOCK 3: API CALL FUNCTION
# ============================================================================
def get_exchange_rate():
    """
    Get currency exchange rate from API
    This function calls a free API to get live GBP to USD and EUR rates
    """
    print("\n💱 Getting exchange rates from API...")
    
    # The API endpoint URL (GBP = British Pounds)
    url = "https://api.exchangerate-api.com/v4/latest/GBP"
    
    try:
        # Step 1: Make API request
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Check if API call was successful
        
        # Step 2: Convert response to JSON format
        data = response.json()
        
        # Step 3: Extract the rates we need (USD and EUR)
        rates = {
            'USD': data['rates']['USD'],  # GBP to USD rate
            'EUR': data['rates']['EUR']   # GBP to EUR rate
        }
        
        # Print the rates
        print(f"✅ Exchange rates: 1 GBP = ${rates['USD']} USD = €{rates['EUR']} EUR")
        return rates
        
    except Exception as e:
        # If API call fails (no internet, API down, etc.)
        print(f"❌ Error getting exchange rates: {e}")
        print("⚠️  Using default rates...")
        
        # Return default/fallback rates
        return {'USD': 1.27, 'EUR': 1.17}


# ============================================================================
# BLOCK 4: DATA COMBINATION FUNCTION
# ============================================================================
def combine_data(books, rates):
    """
    Combine book data with currency conversion
    This function takes scraped books and API rates, then converts all prices
    """
    print("\n🔄 Converting prices...")
    
    # Create empty list for combined data
    combined = []
    
    # Loop through each book
    for book in books:
        # Step 1: Remove the £ symbol and convert to number
        price_gbp = float(book['price'].replace('£', ''))
        
        # Step 2: Calculate prices in USD and EUR using API rates
        # Step 3: Create a new dictionary with all three prices
        combined.append({
            'title': book['title'],                                      # Book title
            'price_gbp': f"£{price_gbp}",                               # Original GBP price
            'price_usd': f"${price_gbp * rates['USD']:.2f}",           # Converted to USD
            'price_eur': f"€{price_gbp * rates['EUR']:.2f}"            # Converted to EUR
        })
    
    # Print success message
    print(f"✅ Converted {len(combined)} items")
    return combined


# ============================================================================
# BLOCK 5: SAVE TO CSV FUNCTION
# ============================================================================
def save_to_csv(data):
    """
    Save data to CSV file
    This function creates a CSV file that can be opened in Excel
    """
    filename = 'books_data.csv'
    
    # Open file for writing
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        # Step 1: Define column names
        fieldnames = ['title', 'price_gbp', 'price_usd', 'price_eur']
        
        # Step 2: Create CSV writer
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        
        # Step 3: Write header row
        writer.writeheader()
        
        # Step 4: Write all data rows
        writer.writerows(data)
    
    print(f"\n💾 Saved to {filename}")


# ============================================================================
# BLOCK 6: SAVE TO JSON FUNCTION
# ============================================================================
def save_to_json(data):
    """
    Save data to JSON file
    This function creates a JSON file with formatted data
    """
    filename = 'books_data.json'
    
    # Open file for writing
    with open(filename, 'w', encoding='utf-8') as f:
        # Write data in JSON format with nice formatting (indent=2)
        json.dump(data, f, indent=2)
    
    print(f"💾 Saved to {filename}")


# ============================================================================
# BLOCK 7: MAIN FUNCTION (THE BOSS)
# ============================================================================
def main():
    """
    Main function - runs everything in order
    This is the main controller that calls all other functions
    """
    # Print welcome message
    print("="*50)
    print("🚀 BOOK SCRAPER + CURRENCY API")
    print("="*50)
    
    # STEP 1: Scrape books from website
    books = scrape_books()
    
    # STEP 2: Get exchange rates from API
    rates = get_exchange_rate()
    
    # STEP 3: Combine scraped data with API data
    final_data = combine_data(books, rates)
    
    # STEP 4: Save combined data to CSV file
    save_to_csv(final_data)
    
    # STEP 5: Save combined data to JSON file
    save_to_json(final_data)
    
    # STEP 6: Display sample data on screen
    print("\n📊 Sample data:")
    print("-"*50)
    print(f"Book: {final_data[0]['title']}")
    print(f"GBP: {final_data[0]['price_gbp']}")
    print(f"USD: {final_data[0]['price_usd']}")
    print(f"EUR: {final_data[0]['price_eur']}")
    print("-"*50)
    print("\n✅ Done!")


# ============================================================================
# BLOCK 8: RUN THE PROGRAM
# ============================================================================
# This line starts the program
# It says: "If this file is run directly, execute the main() function"
if __name__ == "__main__":
    main()
