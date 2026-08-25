from flask import Flask
#$env:FLASK_DEBUG="1"  ----this is commond used to contiounsely debug mode om

app = Flask(__name__)

@app.route('/')   # function start from @ then the functon is decarator
def hello_world():
    return 'Hello World!!!'

# @app.route('/<name>')
# def hello_world(name):
#     return f'Hello {name}!!'

# @app.route('/<name>')
# def hello_world(name):
#     return f'Hi My Name IS: {name}!!!'

# @app.route("/user/<int:age>")
# def Show_age(age):
#     return f'This my age {age}'

#approch 1
# import controller.user_controller
# import  controller.proudctcontroller

#approch2
#from controller import user_controller, proudctcontroller

#approch3
from controller import *
from Model import *