from flask import Blueprint , redirect , render_template , request , url_for , flash,session
from app import db
from app.models import Users
auth_bp = Blueprint('auth', __name__)
@auth_bp.route("/login",methods=['GET','POST'])
def login():
    if request.method=="POST":
        username=request.form.get("username")
        password=request.form.get("password")
        user = Users.query.filter_by(username=username, password=password).first()

        if user:
            session['user']=username
            flash("Logined Successfully",'success')
            return redirect(url_for('tasks.view_tasks'))
        else:
            flash("Invalid Credentials !",'danger')
            return redirect(url_for('auth.tasks.view_tasks'))
    return render_template("login.html")

@auth_bp.route("/register",methods=['GET','POST'])
def register():
    if request.method=="POST":
        username=request.form.get("username")
        password=request.form.get("password")

        existing_user = Users.query.filter_by(username=username).first()
        if existing_user:
            flash("User already exists!", "danger")
        else:
            # Create new user
            new_user = Users(username=username, password=password)
            db.session.add(new_user)
            db.session.commit()
            flash("Registered Successfully !","success")
            return redirect(url_for('auth.login'))
    return render_template("register.html")

@auth_bp.route('/logout')
def logout():
    session.pop('user',None)
    flash("Logout Successfully !",'info')
    return redirect(url_for('auth.login'))

    