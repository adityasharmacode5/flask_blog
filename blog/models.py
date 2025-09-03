from blog import db

class Sign_in(db.Model):
    id= db.Column(db.Integer,primary_key=True)
    email=db.Column(db.String,nullable=False)
    password=db.Column(db.String,nullable=False)
    user_name=db.Column(db.String,nullable=False)



class Blogs(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    titel=db.Column(db.String(50),nullable=False)
    desc=db.Column(db.String(200000),nullable=False)
    written_by=db.Column(db.String(50),nullable=False)
    highlight=db.Column(db.String(10000),nullable=False)
    def __repr__(self):
        return f'{self.titel}--{self.desc}--{self.written_by}-- {self.highlight}'