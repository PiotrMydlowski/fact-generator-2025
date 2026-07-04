"""
2025 by PM
Based on a web tutorial
----------------------------------------------
"""
import json
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from pywebio.input import *
from pywebio.output import *
from pywebio import start_server

# URL of fact gen
URL = 'https://uselessfacts.jsph.pl/api/v2/facts/random'


def addHeader():
    #Function adds the app header
    put_html(
        '<p align="left">'
        '<h2>Quick Fact Generator</h2>'
        '</p>'
        )


def addButton():
    #Function adds the button
    put_buttons(
        [dict(label='Click me', value='outline-success', color='outline-success')],
        onclick=getFact
    )
    

def getWebsiteText():
    #Function getting website text with playwright
    html = ''
    # Open browser
    with sync_playwright() as p:
        # Provide the full path to the Chromium or Chrome executable
        browser = p.chromium.launch(executable_path='/opt/brave.com/brave/brave', headless=True)

        # Go to page
        page = browser.new_page()
        page.goto(URL)
        page.wait_for_load_state()
        # Get website full text as html
        html = page.content()
        #Find and parse response text using BS library
        soup = BeautifulSoup(html, 'html.parser')
        html = soup.find('pre')
        html = html.get_text() if html else None
        
    return html
        

def getFact(_):
    #Button action function getting a fact and reloading layout
    #Clear the screen from previously set data 
    clear()
    addHeader()
    response = getWebsiteText()
    print(response)
    #Using str as json and extracting data
    data = json.loads(response)
    useless_fact = data['text']
    
    #Printing the fact text
    style(put_text(useless_fact), 'color:blue; font-size: 30px')
    addButton()


def main():
    #Main function
    addHeader()
    addButton()


if __name__ == '__main__':
    start_server(main, debug=True, port=8080)
    
