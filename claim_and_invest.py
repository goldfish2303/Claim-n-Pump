import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from dotenv import load_dotenv
import requests
import sys
import time
import random
import os

load_dotenv()

def human_like_typing(element, text):
    """Types text character by character with random delays"""
    for char in text:
        element.send_keys(char)
        time.sleep(random.uniform(0.05, 0.2))

def rand_delay():
    return 0.5 * random.uniform(0.7, 2)

def move_nat(driver, target):
    """Natural mouse movement to element"""
    size = target.size
    click_x = int(size["width"] * random.uniform(0.3, 0.7))
    click_y = int(size["height"] * random.uniform(0.3, 0.7))
    
    actions = ActionChains(driver)
    actions.move_to_element_with_offset(target, 0, 0)
    
    steps = 10
    dx = click_x / steps
    dy = click_y / steps
    
    for i in range(steps):
        actions.move_by_offset(dx, dy)
        actions.pause(0.01 * random.uniform(0.7, 1.3))
    
    actions.perform()

def get_auth_cookies(driver):
    """Extract authentication cookies from browser"""
    cookies = driver.get_cookies()
    cookie_dict = {}
    
    for cookie in cookies:
        if cookie['name'] == 'cf_clearance':
            cookie_dict['cf_clearance'] = cookie['value']
        elif cookie['name'] == '__Secure-better-auth.session_token':
            cookie_dict['__Secure-better-auth.session_token'] = cookie['value']
    
    return cookie_dict

def get_balance(cookies):
    """Get current balance from portfolio"""
    headers = {
        'User-Agent': os.getenv("USER_AGENT", "Mozilla/5.0"),
        'Accept': '*/*',
        'Accept-Language': 'en-US,en;q=0.5',
        'Referer': 'https://rugplay.com',
        'Connection': 'keep-alive',
    }
    
    response = requests.get('https://rugplay.com/api/portfolio/total', 
                          cookies=cookies, headers=headers)
    data = response.json()
    
    # Get available balance (not in coins)
    balance = float(data.get('balance', 0))
    return balance

def buy_prest5(cookies, amount):
    """Buy PREST5 coin with specified amount"""
    headers = {
        'User-Agent': os.getenv("USER_AGENT", "Mozilla/5.0"),
        'Accept': '*/*',
        'Accept-Language': 'en-US,en;q=0.5',
        'Referer': 'https://rugplay.com/coin/PREST5',
        'Content-Type': 'application/json',
        'Origin': 'https://rugplay.com',
        'Connection': 'keep-alive',
    }
    
    json_data = {
        'type': 'BUY',
        'amount': float(amount),
    }
    
    response = requests.post('https://rugplay.com/api/coin/PREST5/trade',
                           cookies=cookies, headers=headers, json=json_data)
    return response.json()

def main():
    if len(sys.argv) != 2:
        print(f"Usage: python3 {sys.argv[0]} [account_gmail]")
        sys.exit(1)
    
    driver = uc.Chrome(headless=False)
    wait = WebDriverWait(driver, 20)
    
    try:
        print("[1/7] Opening rugplay.com...")
        driver.get("https://rugplay.com")
        
        print("[2/7] Clicking sign in button...")
        sign_in = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[normalize-space()='sign in']")))
        sign_in.click()
        
        print("[3/7] Clicking Google sign in...")
        google_sign_in = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//*[@id='bits-c8']/div[2]/button[1]/span[1]")))
        google_sign_in.click()
        
        # Google login flow
        email_input = wait.until(EC.element_to_be_clickable((By.ID, "identifierId")))
        move_nat(driver, email_input)
        time.sleep(rand_delay())
        human_like_typing(email_input, sys.argv[1])
        
        next_button = wait.until(EC.element_to_be_clickable((By.ID, "identifierNext")))
        time.sleep(rand_delay())
        move_nat(driver, next_button)
        time.sleep(rand_delay())
        next_button.click()
        
        time.sleep(rand_delay())
        password_input = wait.until(EC.element_to_be_clickable((By.NAME, "Passwd")))
        move_nat(driver, password_input)
        time.sleep(rand_delay())
        human_like_typing(password_input, os.getenv("PASSWORD"))
        
        signin_button = driver.find_element(By.ID, "passwordNext")
        time.sleep(rand_delay())
        move_nat(driver, signin_button)
        time.sleep(rand_delay())
        signin_button.click()
        time.sleep(rand_delay())
        
        print("[4/7] Claiming daily reward...")
        claim_daily = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "/html/body/div[1]/div[1]/div[1]/div[2]/div[1]/div[2]/div[2]/div[1]/div[1]/button[1]")))
        claim_daily.click()
        
        # Wait a moment for the claim to process
        time.sleep(2)
        
        print("[5/7] Getting authentication cookies...")
        cookies = get_auth_cookies(driver)
        
        print("[6/7] Checking balance...")
        balance = get_balance(cookies)
        print(f"    Available balance: {balance}")
        
        if balance > 0:
            print(f"[7/7] Investing {balance} into PREST5...")
            result = buy_prest5(cookies, balance)
            print(f"    Trade result: {result}")
            print("\n✅ SUCCESS! Daily claimed and invested into PREST5")
        else:
            print("[7/7] No balance available to invest")
            print("\n⚠️  Daily claimed but no funds to invest")
        
        # Keep browser open for a moment to see results
        time.sleep(3)
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        driver.quit()

if __name__ == '__main__':
    main()
