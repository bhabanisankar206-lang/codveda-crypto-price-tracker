# 💰 Crypto Price Tracker

A command-line Cryptocurrency Price Tracker developed in Python as part of the **Python Development Internship** at **Codveda Technology**.

## 📌 Project Description

This application allows users to fetch real-time cryptocurrency market information using the **CoinGecko API**. Users simply enter the name of a cryptocurrency (such as Bitcoin or Ethereum), and the application displays its current price, market rank, market capitalization, 24-hour trading volume, and 24-hour price change. The application also handles invalid cryptocurrency names and network-related errors gracefully.

## ✨ Features

- 💰 Get real-time cryptocurrency prices
- 📈 View 24-hour price change
- 🏆 Display market rank
- 💹 Display market capitalization
- 📊 Display 24-hour trading volume
- 🔍 Search cryptocurrencies by name
- ⚠️ Handles invalid cryptocurrency names
- 🌐 Fetches live data using CoinGecko API
- 🚪 Simple command-line interface

## 🛠️ Technologies Used

- Python 3
- Requests Library
- CoinGecko API

## 📂 Project Structure

```
Crypto_Price_Tracker/
│── crypto_tracker.py
│── requirements.txt
│── README.md
```

## 🚀 How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/bhabanisankar206-lang/codveda-crypto-price-tracker.git
   ```

2. Open the project folder.

3. Install the required library:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the program:

   ```bash
   python crypto_tracker.py
   ```

## 💻 Sample Output

```
=============================================
          CRYPTO PRICE TRACKER
=============================================

Enter Cryptocurrency Name: bitcoin

Name            : Bitcoin
Current Price   : $63719
24h Change      : 1.30%
Market Rank     : #1
Market Cap      : $1,278,458,567,514
24h Volume      : $23,213,965,978
```

### ❌ Invalid Input Example

```
Enter Cryptocurrency Name: abcdxyz

Cryptocurrency not found or unable to fetch data.
```

## 📚 Requirements

```
requests==2.34.2
```

## 📚 Concepts Used

- Functions
- API Integration
- HTTP GET Requests
- JSON Data Handling
- User Input
- Conditional Statements (`if-else`)
- Exception Handling
- Error Handling
- Modular Programming

## 🎯 Learning Outcome

This project helped me improve my understanding of:

- Working with REST APIs
- Sending HTTP requests using the Requests library
- Processing JSON responses
- Exception handling in Python
- User input validation
- Displaying formatted data
- Writing clean and reusable Python code
- Building real-world API-based applications

## 👨‍💻 Author

**Bhabani Sankar Das**

Python Development Intern  
Codveda Technology