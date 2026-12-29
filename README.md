# Web Scraper for Headlines & Quotes

**InternCircle – Project 04 | Python Programming**

## 1. Project overview
This project collects publicly available practice quotes from `https://quotes.toscrape.com/`.
It uses Python `requests` to download web pages and `BeautifulSoup` to extract quote text,
author names and tags. The collected information is saved in JSON and readable text files.

## 2. Objectives
- Send HTTP requests and check the response.
- Inspect and parse HTML elements.
- Extract quote text, author and tags.
- Follow the website's Next page link.
- Save clean data as JSON and TXT.
- Display a short summary of the collected data.

## 3. Tools and technologies
- Python 3
- requests
- beautifulsoup4
- VS Code or any Python editor
- Internet connection

## 4. Project files
- `scraper.py` – main scraping program.
- `requirements.txt` – required Python packages.
- `quotes.json` – created automatically after running the program.
- `quotes.txt` – readable output created automatically.
- `README.md` – project documentation.

## 5. Installation and execution

### Step 1 – Install Python
Install Python 3 from the official Python website and enable **Add Python to PATH**
during installation. Confirm in the VS Code terminal:

```bash
python --version
```

### Step 2 – Open the project
Extract the ZIP file. In VS Code, select **File → Open Folder** and open
the `web_scraper_project` folder.

### Step 3 – Install packages
Open **Terminal → New Terminal** and run:

```bash
python -m pip install -r requirements.txt
```

### Step 4 – Run the scraper

```bash
python scraper.py
```

The program requests the practice website, extracts quotes from the available pages,
and creates `quotes.json` and `quotes.txt` in the same folder.

## 6. How the program works
1. `requests.get()` downloads a page using a descriptive User-Agent and a timeout.
2. `raise_for_status()` reports unsuccessful HTTP responses.
3. `BeautifulSoup(..., "html.parser")` parses the HTML.
4. `soup.select("div.quote")` selects each quote card.
5. `select_one()` extracts the quote and author; `select()` collects tags.
6. The Next link is followed until no next page exists.
7. `time.sleep(1)` adds a polite delay between page requests.
8. `json.dump()` saves structured JSON; the text writer creates a readable file.
9. `Counter` finds the most frequently quoted author and common tag.

## 7. Data source and permission note
The project uses `quotes.toscrape.com`, a website specifically provided for practising
web scraping. The InternCircle Project 04 learner guide identifies it as safe and
allowed for the main exercise. This project does not access login-protected pages or
collect personal data. It uses a one-second delay between page requests.

For any other website, check its terms of use and `robots.txt` first. Do not scrape
restricted content or send rapid repeated requests.

## 8. Expected output
After a successful run:
- `quotes.json` contains quote, author and tag records.
- `quotes.txt` contains the same records in readable form.
- The terminal displays the total number of quotes, the most quoted author and
  the most common tag.

The exact totals depend on the website content at the time the program is run.

## 9. Error handling
The program handles timeout, HTTP, network and file errors. It also checks whether
the quote and author elements exist before extracting text.

## 10. Conclusion
The project demonstrates HTTP request handling, HTML parsing, CSS selector-based
extraction, pagination, polite scraping, JSON/TXT file handling and basic data analysis.
