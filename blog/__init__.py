from flask import Flask
from flask_sqlalchemy import SQLAlchemy


app=Flask(__name__)
app.secret_key='my_fucking_key'
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///blog.db'
app.config['SQLALCHREMY_TRACK_MODIFICATION']=False
db=SQLAlchemy(app)

from blog import routes