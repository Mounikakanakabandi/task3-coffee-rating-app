from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)

coffees = [
    {"id": 1, "name": "Ethiopian Yirgacheffe", "votes": 125, "image": "https://picsum.photos/200?1"},
    {"id": 2, "name": "Sumatra Mandheling", "votes": 150, "image": "https://picsum.photos/200?2"},
    {"id": 3, "name": "Cold Brew Nitro", "votes": 120, "image": "https://picsum.photos/200?3"},
    {"id": 4, "name": "Vanilla Latte", "votes": 125, "image": "https://picsum.photos/200?4"},
    {"id": 5, "name": "Mexican Chiapas", "votes": 120, "image": "https://picsum.photos/200?5"},
    {"id": 6, "name": "Cold Coffee", "votes": 50, "image": "https://picsum.photos/200?6"},
    {"id": 7, "name": "Cappuccino", "votes": 100, "image": "https://picsum.photos/200?7"}
]

@app.route('/')
def home():
    return render_template('index.html', coffees=coffees)

@app.route('/vote/<int:id>')
def vote(id):
    for coffee in coffees:
        if coffee["id"] == id:
            coffee["votes"] += 1
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)