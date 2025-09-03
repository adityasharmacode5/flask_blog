from blog import app
from flask import render_template,redirect,url_for,session,request,flash
from blog import db
from blog.models import Sign_in,Blogs



@app.route('/')
def home():
    bblog=Blogs.query.all()

    return render_template('home.html',bblog=bblog)

@app.route('/sign_in', methods=['GET','POST'])
def sign_in():
    if request.method=='POST':
        email=request.form['email']
        password=request.form['password']
        user_name=request.form['user_name']
        new_user=Sign_in(email=email,password=password,user_name=user_name)
        db.session.add(new_user)
        db.session.commit()
        
    return render_template('sign_in.html')
    

@app.route('/login')
def login():
    if request.method=='POST':
        email_log=request.form['email_log']
        password_log=request.form['password_log']
        user=Sign_in.query.filter_by(email=email_log,password=password_log).first()
        if user:
            session['user']=user.email
            flash('you are logged in successfully',category='success')
            return redirect(url_for('write_blog'))
        else:
            flash('your email or password are wrong check them carefully',category='danger')
    return render_template('login.html')    

@app.route('/logout/<int:id>')
def logout(id):
    session.pop(id=id)
    return redirect(url_for('home'))

@app.route('/write_blog', methods=['GET','POST'])
def write_blog():
    if request.method=='POST':
        titel=request.form['titel']
        desc=request.form['desc']
        written_by=request.form['written_by']
        highlight =request.form['highlight']
        bblog=Blogs(titel=titel,desc=desc,written_by=written_by,highlight=highlight)
        db.session.add(bblog)
        db.session.commit()
    return render_template('write_blog.html')    

@app.route('/blog_delete/<int:id>')
def blog_delete(id):
    bblog=Blogs.query.filter_by(id=id).first()
    db.session.delete(bblog)
    db.session.commit()
    return redirect(url_for('home'))