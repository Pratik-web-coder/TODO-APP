from app import createapp , db 
from app.models import Task

app=createapp()

with app.app_context():
    db.create_all()

if __name__=="__main__":
    app.run(debug=True)