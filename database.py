from app import app, db, User, Resource, Mentor
from werkzeug.security import generate_password_hash

def create_sample_data():
    with app.app_context():
        # Create sample user
        if not User.query.first():
            admin = User(
                username='admin',
                email='admin@cyphertalk.edu',
                password=generate_password_hash('admin123', method='sha256')
            )
            db.session.add(admin)
        
        # Create sample resources
        if not Resource.query.first():
            resources = [
                Resource(
                    title='Computer Science PYQ 2023',
                    description='Previous year questions with solutions',
                    resource_type='pyq',
                    semester='6',
                    subject='Computer Science',
                    year=2023
                ),
                Resource(
                    title='Mathematics Complete Notes',
                    description='Comprehensive notes for all chapters',
                    resource_type='notes',
                    semester='2',
                    subject='Mathematics'
                ),
            ]
            db.session.add_all(resources)
        
        # Create sample mentors
        if not Mentor.query.first():
            mentors = [
                Mentor(
                    name='Dr. Sarah Johnson',
                    email='sarah@alumni.edu',
                    company='Google',
                    position='Senior Software Engineer',
                    graduation_year=2015,
                    expertise='Machine Learning, AI',
                    bio='Passionate about helping students succeed in tech careers.'
                ),
                Mentor(
                    name='John Smith',
                    email='john@alumni.edu',
                    company='Microsoft',
                    position='Product Manager',
                    graduation_year=2018,
                    expertise='Product Management, Career Growth',
                    bio='Experienced in guiding students for tech interviews.'
                ),
            ]
            db.session.add_all(mentors)
        
        db.session.commit()
        print("Sample data created successfully!")

if __name__ == '__main__':
    create_sample_data()