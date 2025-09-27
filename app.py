from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)
@app.route("/")
def home():
    now = datetime.now()
    current_year = now.year
    current_month = now.strftime("%B") # "September"
    return render_template("index.html", year=current_year, month=current_month)

@app.route("/about")
def milliesfacts():
    factsAboutMillie = ["Millie is 101 pounds.","Millie's favorite toy is a sock.", "Millie is a Tibetan Mastiff mix."]    
   
    factOne = factsAboutMillie[0]
    factTwo = factsAboutMillie[1]
    factThree = factsAboutMillie[2]
        
       
    return render_template("/about.html", factOne = factOne, factTwo = factTwo, factThree = factThree)





    



      

    



