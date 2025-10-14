#Importing modules and setup
from flask import Flask, render_template, request
from openai import OpenAI
import os
from dotenv import load_dotenv

#Initializing app and API Client
load_dotenv() #loads .env file
app = Flask(__name__) #Creates the flask app
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY")) #Connects to openai using my key

#Route definition: Flask app handles web page and user input
@app.route("/", methods=["GET", "POST"])
def home():
    #Setting up summary variable
    summary = ""
    if request.method == "POST": #Checked if the user submitted the form (clicked summarize)
        notes = request.form["notes"] #geting the user's notes
        
        #Sending notes to OpenAI API
        response = client.chat.completions.create(
            model = "gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You summarize text clearly and concisely."},
                {"role": "user", "content": f"Summarize these notes:\n{notes}"}
            ]
        )
        #Takes the summary and stores in the summary variable.
        summary = response.choices[0].message.content
        
    #Send everything to the webpage
    return render_template("index.html", summary = summary) #Connects python backend to html frontend

#Run the app
if __name__ == "__main__":
    app.run(debug=True)
        
        
    
        