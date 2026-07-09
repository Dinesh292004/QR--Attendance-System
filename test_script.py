from app import create_app, db
from app.models.models import User, Professor, Subject
from flask_jwt_extended import create_access_token
import json

app = create_app('development')
with app.app_context():
    # Find a professor user
    user = User.query.filter_by(role='professor').first()
    
    token = create_access_token(identity=str(user.id), additional_claims={"id": user.id, "role": user.role})
    
    with app.test_client() as client:
        headers = {"Authorization": f"Bearer {token}"}
        # Clear out subject if it exists so we can create it
        Subject.query.filter_by(code='M101').delete()
        db.session.commit()

        res = client.post("/api/professor/subjects", json={"name":"Math", "code":"M101", "department":"CS"}, headers=headers)
        print("POST Response Status:", res.status_code)
        print("POST Response Data:", res.data)
        
        res = client.get("/api/professor/subjects", headers=headers)
        print("GET Response Status:", res.status_code)
        print("GET Response Data:", res.data)
