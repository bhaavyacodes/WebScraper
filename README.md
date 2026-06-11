# 📚 Web Scraper

A Python-based web scraping project developed using **Requests** and **BeautifulSoup**. The scraper extracts structured data from websites and stores the results in **JSON** and **CSV** formats for further analysis and processing.

---

## 🎯 Objective

To extract useful information from websites using Python-based web scraping techniques and convert it into a structured, machine-readable format.

To demonstrate the use of HTTP requests, HTML parsing, data extraction, and data storage while building a foundation for scalable web automation and scraping solutions.

---

## 🛠️ Technologies Used

* Python
* Requests
* BeautifulSoup4
* JSON
* CSV

---

## ✨ Features

* Sends HTTP requests to retrieve webpage content
* Parses HTML using BeautifulSoup
* Extracts structured information from webpages
* Stores extracted data in JSON format
* Stores extracted data in CSV format
* Generates organized and reusable datasets

---

## 📂 Project Structure

```text
├── scraper.py
├── exporter.py
├── output.json
├── output.csv
├── requirements.txt
└── README.md
```

---

## 📊 Current Implementation & Customization

The current implementation is configured to scrape book information from the **Books to Scrape** website.

Extracted fields include:

* Title
* Price
* Availability

This implementation serves as a practical example of the scraper's workflow and can be adapted for other websites by modifying:

* HTML tags
* CSS classes
* Element selectors

used during data extraction.

Since every website has a unique HTML structure, the scraping logic may need to be adjusted to match the target website. By updating the target selectors, the scraper can be customized to extract various types of information such as product listings, news articles, blog content, job postings, and other publicly accessible data.

---

## 🥏 Sample Output

The repository includes sample output files generated during testing:

- output.json
- output.csv

---

## ⚠️ Limitations

* Works best with websites whose content is available directly in the HTML source code.
* Websites that require authentication, CAPTCHA verification, or anti-bot protection may restrict scraping attempts.
* Websites that load content dynamically using JavaScript may not return complete data when accessed through Requests alone.
* The current implementation is tailored for the Books to Scrape website.

---

## 🚀 Future Enhancements

Potential improvements that can be added in future versions include:

* Support for scraping multiple pages automatically (pagination).
* Exporting data directly to databases such as SQLite or MongoDB.
* User-defined scraping targets through a graphical interface or configuration file.
* Enhanced error handling and logging mechanisms.
* Scheduling automated scraping tasks.
* Integration with Selenium or Playwright to interact with websites that render content using JavaScript.
* Support for scraping dynamic, JavaScript-driven websites that cannot be fully processed using Requests and BeautifulSoup alone.
* Implementation of data cleaning and preprocessing before export.

---

## 🚀 Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

```bash
python scraper.py
```

After execution, the extracted data will be available in:

```text
output.json
output.csv
```

---

## 📌 Learning Outcomes

Through this project, the following concepts were explored:

* HTTP Requests
* HTML Parsing
* Web Scraping
* Data Extraction
* JSON Handling
* CSV Handling
* Python File Management
* Structured Data Storage

---
