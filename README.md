BetterSkin
CSC 235 - Final Project

Project Description:
BetterSkin is a website that allows users to generate a personalized skincare routine
based on their skin type and primary concern. Users can also browse skincare products,
add or remove these products to their routines, and access their previously saved routines.

Technologies used:
HTML5, CSS, Bootstrap5, JavaScript, Python, Flask, Jinja2, SQLite, and The Beauty API

Requirements:
- Python 3
- VS Code
- Internet connection
- An active key from The Beauty API

Setup Instructions for Mac:
1. Unzip the BetterSkin folder and open it up in VS Code
2. Open a new terminal and create a virtual environment by entering:
    python3 -m venv venv
3. Activate the virtual environment by entering:
    source venv/bin/activate
4. Install the required packages by entering:
    python -m pip install Flask requests
5. Enter this command:
    read -s BEAUTY_API_KEY
6. Enter your API key and press Enter
7. Export the API key by entering:
    export BEAUTY_API_KEY
8. Run the application by entering:
    python app.py  
9. Open the following URL in your browser:
    http://127.0.0.1:5000

Using BetterSkin:
1. Complete the questionnaire to generate a morning and an evening skincare routine.
2. Use the Product Browser to search and filter skincare products.
3. Add, change, or remove products from a saved routine.
4. Go to Saved Routines to access previously created and saved routines.

Database:
The SQLite database (betterskin.db) is in the project folder.
It has three related tables which are routines, products, and routine_items.
The ER diagram is also in the zipped folder.

External API:
I used The Beauty API to retrieve product information and images. 
An active API key is necessary for the Product Browser but the questionnaire and saved
routines can still be accessed without it.

GitHub Repository:
https://github.com/juliaeva98/BetterSkin

Video Walkthrough:
https://owlssouthernct-my.sharepoint.com/:v:/r/personal/petrusj2_southernct_edu/_layouts/15/stream.aspx?id=%2Fpersonal%2Fpetrusj2_southernct_edu%2FDocuments%2FRecordings%2FMeeting%20with%20Petrus%2C%20Julia%20E.-20261213_192621-Meeting%20Recording.mp4&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXcifX0%3D&share=cQpEhiy0NwGcR5fwauQPKv5yEgUDHK2105D5bCa1Kw1TUPN0nw