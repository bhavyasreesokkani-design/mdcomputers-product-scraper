# MDComputers Product Scraper

A Python web scraper that searches MDComputers for a given product and extracts product details.

## Features

* Search MDComputers using a product name
* Extract product name
* Extract product price
* Extract product URL
* Display results in the terminal

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd mdcomputers-product-scraper
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run:

```bash
python scraper.py
```

Enter a search term when prompted.

Example:

```text
Enter product to search: external harddrive
```

The script will display the products found along with their price and URL.

## Technologies

* Python
* Requests
* BeautifulSoup
* HTML parsing
