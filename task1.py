import requests
from bs4 import BeautifulSoup

# Website URL
url = "https://books.toscrape.com"

# Send a request to the website
response = requests.get(url)

# Parse the HTML content
soup = BeautifulSoup(response.text, "html.parser")

# Find all book titles (inside <h3> tags with 'title' attribute)
books = soup.find_all("h3")

# Print the book titles
print("Book Titles:")
for book in books:
    title = book.a["title"]
    print("-", title)
