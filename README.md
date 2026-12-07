# 🕸️ Web Scraping with Python

## 📌 Project Overview

This project demonstrates the fundamentals of **Web Scraping using Python**. It extracts book information from [Books to Scrape](https://books.toscrape.com/), a website specifically designed for practicing web scraping.

The project collects book details from multiple pages, processes the extracted information, and organizes the data into a structured format using Pandas.

## 🎯 Project Objectives

- Understand the fundamentals of web scraping.
- Send HTTP requests using the Requests library.
- Extract HTML content using BeautifulSoup.
- Navigate and parse HTML elements.
- Collect structured information from multiple web pages.
- Store extracted data using Pandas.

## 🛠️ Technologies & Libraries Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Requests | Sending HTTP requests |
| BeautifulSoup | Parsing HTML content |
| Pandas | Data processing and organization |
| Time | Managing request delays |
| OS | File and directory operations |

## 📊 Data Extracted

The scraper collects the following information:

- Book Title
- Book Price
- Book Availability
- Book Rating
- Product Information

## ⚙️ How It Works

1. **Send HTTP Requests:** Requests library fetches the HTML content of the target website.
2. **Parse HTML:** BeautifulSoup processes the HTML structure.
3. **Extract Information:** Relevant book details are extracted using HTML tags and CSS selectors.
4. **Handle Multiple Pages:** The scraper navigates through multiple catalogue pages.
5. **Organize Data:** Pandas structures the collected information into a DataFrame.
6. **Export Data:** Extracted information can be saved in CSV format for further analysis.

## 📂 Project Structure

```text
Web-Scraping/
│
├── web_scraping.py
├── books_data.csv
└── README.md
```

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to the Project Directory

```bash
cd Web-Scraping
```

### 3. Install Required Libraries

```bash
pip install requests beautifulsoup4 pandas
```

### 4. Run the Script

```bash
python web_scraping.py
```

## 📚 Learning Outcomes

Through this project, I gained practical experience with:

- HTTP requests and responses.
- HTML parsing and web page navigation.
- Finding and extracting elements using BeautifulSoup.
- Handling multiple web pages.
- Working with structured data using Pandas.
- Basic exception handling.
- Organizing scraped information for further analysis.

## 🌐 Practice Website

[Books to Scrape](https://books.toscrape.com/)

This website provides a safe practice environment for learning web scraping.

## 👩‍💻 Author

**Sneha Sharma**

Aspiring Data Scientist | Python Learner

[GitHub](https://github.com/sneha0984321-code)

---

⭐ If you find this project interesting, feel free to explore the repository!
