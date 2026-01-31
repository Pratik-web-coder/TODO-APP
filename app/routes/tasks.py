from flask import Blueprint , redirect , render_template , request , url_for , flash,session
from app import db
from app.models import Task

task_bp=Blueprint('tasks',__name__)

@task_bp.route('/')
def view_tasks():
    if 'user' not in session:
        return redirect(url_for('auth.login'))
    tasks=Task.query.all()
    return render_template("tasks.html" , tasks=tasks)

@task_bp.route("/add",methods=['POST'])
def add_task():
    if 'user' not in session:
        return redirect(url_for('auth.login'))
    title=request.form.get('title')
    if title:
        new_task=Task(title=title,status='Pending')
        db.session.add(new_task)
        db.session.commit()
        flash("Task Added Successfully !","success")
        
    return redirect(url_for("tasks.view_tasks"))

@task_bp.route("/toggle/<int:task_id>", methods=['POST'])
def toggle_status(task_id):
    tasks=Task.query.get(task_id)
    if tasks:
        if tasks.status=="Pending":
            tasks.status="Working"
        elif tasks.status=="Working":
            tasks.status="Done"
        else:
            tasks.status="Pending"
        db.session.commit()
    return redirect(url_for('tasks.view_tasks'))

@task_bp.route('/clear/<int:task_id>',methods=['POST'])
def clear_tasks(task_id):
    task = Task.query.get(task_id)
    db.session.delete(task)
    db.session.commit()
    flash("Task Deleted Successfully",'info')
    return redirect(url_for('tasks.view_tasks'))
    