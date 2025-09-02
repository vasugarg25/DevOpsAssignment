from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from bson.errors import InvalidDocument

app = Flask(__name__)

# MongoDB Atlas connection
client = MongoClient("mongodb+srv://vasugarg2501:r1BeByWv9pwytKSZ@cluster0.1cj8jmm.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")
db = client["mydatabase"]
collection = db["mycollection"]

@app.route('/', methods=['GET', 'POST'])
def form():
    error = None
    if request.method == 'POST':
        try:
            name = request.form['name']
            email = request.form['email']
            data = {"name": name, "email": email}
            collection.insert_one(data)
            return redirect(url_for('success'))
        except Exception as e:
            error = str(e)
    return render_template('form.html', error=error)

@app.route('/success')
def success():
    return render_template('success.html')

if __name__ == '__main__':
    app.run(debug=True)