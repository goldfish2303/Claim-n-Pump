# Claim-n-Pump

This script is specifically for https://rugplay.com/coin/PREST5
Remember to edit some lines for other coins

Parts of this script is based on repos: https://github.com/inyourface34456/rug_auto_daily and 
https://github.com/inyourface34456/rugplay_auto_hold


## **Features:**

1. **Claims daily reward** using browser automation
2. **Extracts authentication cookies** from the browser session
3. **Gets your current balance** via API
4. **Invests 100% of available balance** into a coin via API

## **Setup:**

Create a `.env` file with:
```env
PASSWORD=your_google_password
USER_AGENT=Mozilla/5.0 (your browser user agent)
```

## **Requirements:**

Create a `requirements.txt`:
```txt
undetected-chromedriver==3.5.5
selenium==4.21.0
python-dotenv==1.2.1
requests==2.32.5
```

## **Usage:**

```bash
pip install -r requirements.txt
python3 claim_and_invest.py "your_email@gmail.com"
```

## **How it works:**

1. Opens browser and logs into rugplay.com via Google
2. Clicks the "claim daily" button
3. Extracts authentication cookies from the logged-in browser session
4. Uses those cookies to make API calls to:
   - Check your balance
   - Buy coin with all available funds

## **Key advantages:**

- No need to manually extract cookies - it gets them from the browser
-  Human-like behavior during login to avoid detection
-  Fast API-based trading after authentication
-  Clear progress indicators
-  Error handling with detailed output

The script keeps the browser open for 3 seconds after completion so you can verify the investment went through.
