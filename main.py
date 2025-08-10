import yfinance as yf
from yahooquery import search
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

app = FastAPI()

# Allow CORS for local frontend dev
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def company_name_to_symbol(company_name):
    try:
        results = search(company_name)
        symbols = [quote['symbol'] for quote in results.get('quotes', [])]
        return symbols if symbols else []
    except Exception as e:
        print(f"Error: {e}")
        return []

def get_company_info_for_symbols(symbols):
    info_list = []
    for symbol in symbols:
        ticker = yf.Ticker(symbol)
        info = ticker.info
        
        company_data = {
            'symbol': symbol,
            'longName': info.get('longName', 'N/A'),
            'sector': info.get('sector', 'N/A'),
            'industry': info.get('industry', 'N/A'),
            'website': info.get('website', 'N/A'),
            'description': info.get('longBusinessSummary', 'N/A'),
            # Financial info
            'marketCap': info.get('marketCap', 'N/A'),
            'regularMarketPrice': info.get('regularMarketPrice', 'N/A'),
            'regularMarketChangePercent': info.get('regularMarketChangePercent', 'N/A'),
            'trailingPE': info.get('trailingPE', 'N/A'),
            'forwardPE': info.get('forwardPE', 'N/A'),
            'beta': info.get('beta', 'N/A'),
            'dividendYield': info.get('dividendYield', 'N/A'),
            'profitMargins': info.get('profitMargins', 'N/A'),
            'revenueGrowth': info.get('revenueGrowth', 'N/A'),
            'earningsGrowth': info.get('earningsGrowth', 'N/A')
        }
        info_list.append(company_data)
    return info_list

@app.get("/api/company")
def get_company(company: str):
    symbols = company_name_to_symbol(company)
    if not symbols:
        return JSONResponse({"error": "No symbols found"}, status_code=404)
    info_list = get_company_info_for_symbols(symbols)
    # Only return the first result for simplicity
    if info_list:
        return info_list[0]
    return JSONResponse({"error": "No info found"}, status_code=404)

# Example usage
company = "Nvidia"
symbols = company_name_to_symbol(company)
print(f"Ticker symbols for '{company}': {symbols}")

company_infos = get_company_info_for_symbols(symbols)
for info in company_infos:
    print("\nSymbol:", info['symbol'])
    print("Name:", info['longName'])
    print("Sector:", info['sector'])
    print("Industry:", info['industry'])
    print("Website:", info['website'])
    print("Market Cap:", info['marketCap'])
    print("Current Price:", info['regularMarketPrice'])
    print("Price Change %:", info['regularMarketChangePercent'])
    print("Trailing P/E:", info['trailingPE'])
    print("Forward P/E:", info['forwardPE'])
    print("Beta (volatility):", info['beta'])
    print("Dividend Yield:", info['dividendYield'])
    print("Profit Margins:", info['profitMargins'])
    print("Revenue Growth:", info['revenueGrowth'])
    print("Earnings Growth:", info['earningsGrowth'])
    print("Description:", info['description'][:200], "...")
