# check_db.py
from app import app, db, User, Resource, Mentor

def check_database():
    with app.app_context():
        print("📊 DATABASE STATUS")
        print("=" * 50)
        
        # Count records
        user_count = User.query.count()
        resource_count = Resource.query.count()
        mentor_count = Mentor.query.count()
        
        print(f"✅ Users: {user_count}")
        print(f"✅ Resources: {resource_count}")
        print(f"✅ Mentors: {mentor_count}")
        
        print("\n📋 USER DETAILS:")
        print("-" * 30)
        users = User.query.all()
        for user in users:
            print(f"👤 {user.username} ({user.email}) - Created: {user.created_at.date()}")
        
        print("\n📚 RESOURCE DETAILS:")
        print("-" * 30)
        resources = Resource.query.all()
        for res in resources:
            print(f"📄 {res.title} - Type: {res.resource_type} - Sem: {res.semester}")
        
        print("\n👨‍🏫 MENTOR DETAILS:")
        print("-" * 30)
        mentors = Mentor.query.all()
        for mentor in mentors:
            status = "🟢 Available" if mentor.is_available else "🔴 Busy"
            print(f"👨‍💼 {mentor.name} - {mentor.position} @ {mentor.company} - {status}")

if __name__ == "__main__":
    check_database()