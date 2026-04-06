from flask import Flask, request, render_template
import os

app = Flask(__name__)
template_folder =  os.path.join(os.path.dirname(__file__), "\Python Web App")


@app.route('/', methods=["GET"])
def index():
    return render_template('index.html')


@app.route('/post', methods=["POST"])
def post():
    return "POST method"


@app.route('/query', methods=["POST"])
def query():
    name = request.args.get("name")
    return "Hi There name is  " + name


@app.route('/form', methods=["POST"])
def form():
    name =  request.form.get("name")
    age =  request.form.get("age")
    
    return  name + "is "  +  str(age) + ' year old'


@app.route('/user/<user_id>', methods=["POST"])
def get_user(user_id):
    return user_id


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
