"""
Database Module
Handles SQLite database operations for persistent data storage
"""

import sqlite3
import json
import os
from pathlib import Path


class ResumeDatabase:
    """SQLite database handler for resume data"""
    
    def __init__(self, db_name="resume_data.db"):
        """Initialize database connection with absolute path"""
        # Get the absolute path to the project root (parent of modules directory)
        current_file = os.path.abspath(__file__)  # /path/to/modules/database.py
        modules_dir = os.path.dirname(current_file)  # /path/to/modules
        project_root = os.path.dirname(modules_dir)  # /path/to/project_root
        
        # Create absolute path to database file in project root
        self.db_path = os.path.join(project_root, db_name)
        self.init_database()
    
    def get_connection(self):
        """Get database connection"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def init_database(self):
        """Create database tables if they don't exist"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Personal information table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS personal_info (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                phone TEXT,
                location TEXT,
                linkedin TEXT,
                portfolio TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Education table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS education (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                degree TEXT NOT NULL,
                institution TEXT NOT NULL,
                field TEXT NOT NULL,
                graduation_year TEXT NOT NULL,
                gpa TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Skills table (technical and soft)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS skills (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                skill_name TEXT NOT NULL UNIQUE,
                skill_type TEXT NOT NULL CHECK(skill_type IN ('technical', 'soft')),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Experience table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS experience (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                job_title TEXT NOT NULL,
                company TEXT NOT NULL,
                start_date TEXT NOT NULL,
                end_date TEXT NOT NULL,
                description TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Projects table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                technologies TEXT NOT NULL,
                description TEXT,
                link TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Certifications table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS certifications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                issuer TEXT NOT NULL,
                date TEXT NOT NULL,
                link TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Target position table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS target_position (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                target_role TEXT NOT NULL,
                target_company TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    # Personal Information Operations
    def save_personal_info(self, data):
        """Save or update personal information"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Check if record exists
            cursor.execute('SELECT id FROM personal_info LIMIT 1')
            existing = cursor.fetchone()
            
            if existing:
                # Update existing
                cursor.execute('''
                    UPDATE personal_info 
                    SET name=?, email=?, phone=?, location=?, linkedin=?, portfolio=?, updated_at=CURRENT_TIMESTAMP
                    WHERE id=?
                ''', (data['name'], data['email'], data['phone'], data['location'], 
                      data['linkedin'], data['portfolio'], existing[0]))
            else:
                # Insert new
                cursor.execute('''
                    INSERT INTO personal_info (name, email, phone, location, linkedin, portfolio)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (data['name'], data['email'], data['phone'], data['location'], 
                      data['linkedin'], data['portfolio']))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error saving personal info: {e}")
            return False
    
    def get_personal_info(self):
        """Retrieve personal information"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM personal_info LIMIT 1')
            row = cursor.fetchone()
            conn.close()
            
            if row:
                return {
                    'name': row['name'],
                    'email': row['email'],
                    'phone': row['phone'],
                    'location': row['location'],
                    'linkedin': row['linkedin'],
                    'portfolio': row['portfolio']
                }
            return {}
        except Exception as e:
            print(f"Error retrieving personal info: {e}")
            return {}
    
    # Education Operations
    def add_education(self, data):
        """Add education entry"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO education (degree, institution, field, graduation_year, gpa)
                VALUES (?, ?, ?, ?, ?)
            ''', (data['degree'], data['institution'], data['field'], 
                  data['graduation_year'], data['gpa']))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error adding education: {e}")
            return False
    
    def get_all_education(self):
        """Retrieve all education entries"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('SELECT id, degree, institution, field, graduation_year, gpa FROM education ORDER BY graduation_year DESC')
            rows = cursor.fetchall()
            conn.close()
            
            return [dict(row) for row in rows]
        except Exception as e:
            print(f"Error retrieving education: {e}")
            return []
    
    def update_education(self, education_id, data):
        """Update education entry"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE education 
                SET degree=?, institution=?, field=?, graduation_year=?, gpa=?, updated_at=CURRENT_TIMESTAMP
                WHERE id=?
            ''', (data['degree'], data['institution'], data['field'], 
                  data['graduation_year'], data['gpa'], education_id))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error updating education: {e}")
            return False
    
    def delete_education(self, education_id):
        """Delete education entry"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('DELETE FROM education WHERE id=?', (education_id,))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error deleting education: {e}")
            return False
    
    # Skills Operations
    def add_skill(self, skill_name, skill_type):
        """Add skill (technical or soft)"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO skills (skill_name, skill_type)
                VALUES (?, ?)
            ''', (skill_name, skill_type))
            conn.commit()
            conn.close()
            return True
        except sqlite3.IntegrityError:
            return False
        except Exception as e:
            print(f"Error adding skill: {e}")
            return False
    
    def get_skills(self, skill_type):
        """Retrieve skills by type (technical or soft)"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('SELECT id, skill_name FROM skills WHERE skill_type=? ORDER BY skill_name', (skill_type,))
            rows = cursor.fetchall()
            conn.close()
            
            return [dict(row) for row in rows]
        except Exception as e:
            print(f"Error retrieving skills: {e}")
            return []
    
    def update_skill(self, skill_id, skill_name, skill_type):
        """Update skill"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE skills 
                SET skill_name=?
                WHERE id=?
            ''', (skill_name, skill_id))
            conn.commit()
            conn.close()
            return True
        except sqlite3.IntegrityError:
            # Skill name already exists
            return False
        except Exception as e:
            print(f"Error updating skill: {e}")
            return False
    
    def delete_skill(self, skill_id):
        """Delete skill"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('DELETE FROM skills WHERE id=?', (skill_id,))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error deleting skill: {e}")
            return False
    
    # Experience Operations
    def add_experience(self, data):
        """Add experience entry"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO experience (job_title, company, start_date, end_date, description)
                VALUES (?, ?, ?, ?, ?)
            ''', (data['job_title'], data['company'], data['start_date'], 
                  data['end_date'], data['description']))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error adding experience: {e}")
            return False
    
    def get_all_experience(self):
        """Retrieve all experience entries"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('SELECT id, job_title, company, start_date, end_date, description FROM experience ORDER BY start_date DESC')
            rows = cursor.fetchall()
            conn.close()
            
            return [dict(row) for row in rows]
        except Exception as e:
            print(f"Error retrieving experience: {e}")
            return []
    
    def update_experience(self, experience_id, data):
        """Update experience entry"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE experience 
                SET job_title=?, company=?, start_date=?, end_date=?, description=?, updated_at=CURRENT_TIMESTAMP
                WHERE id=?
            ''', (data['job_title'], data['company'], data['start_date'], 
                  data['end_date'], data['description'], experience_id))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error updating experience: {e}")
            return False
    
    def delete_experience(self, experience_id):
        """Delete experience entry"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('DELETE FROM experience WHERE id=?', (experience_id,))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error deleting experience: {e}")
            return False
    
    # Projects Operations
    def add_project(self, data):
        """Add project entry"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO projects (name, technologies, description, link)
                VALUES (?, ?, ?, ?)
            ''', (data['name'], data['technologies'], data['description'], data['link']))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error adding project: {e}")
            return False
    
    def get_all_projects(self):
        """Retrieve all projects"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('SELECT id, name, technologies, description, link FROM projects ORDER BY created_at DESC')
            rows = cursor.fetchall()
            conn.close()
            
            return [dict(row) for row in rows]
        except Exception as e:
            print(f"Error retrieving projects: {e}")
            return []
    
    def update_project(self, project_id, data):
        """Update project entry"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE projects 
                SET name=?, technologies=?, description=?, link=?, updated_at=CURRENT_TIMESTAMP
                WHERE id=?
            ''', (data['name'], data['technologies'], data['description'], data['link'], project_id))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error updating project: {e}")
            return False
    
    def delete_project(self, project_id):
        """Delete project entry"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('DELETE FROM projects WHERE id=?', (project_id,))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error deleting project: {e}")
            return False
    
    # Certifications Operations
    def add_certification(self, data):
        """Add certification entry"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO certifications (name, issuer, date, link)
                VALUES (?, ?, ?, ?)
            ''', (data['name'], data['issuer'], data['date'], data['link']))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error adding certification: {e}")
            return False
    
    def get_all_certifications(self):
        """Retrieve all certifications"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('SELECT id, name, issuer, date, link FROM certifications ORDER BY date DESC')
            rows = cursor.fetchall()
            conn.close()
            
            return [dict(row) for row in rows]
        except Exception as e:
            print(f"Error retrieving certifications: {e}")
            return []
    
    def update_certification(self, cert_id, data):
        """Update certification entry"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE certifications 
                SET name=?, issuer=?, date=?, link=?, updated_at=CURRENT_TIMESTAMP
                WHERE id=?
            ''', (data['name'], data['issuer'], data['date'], data['link'], cert_id))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error updating certification: {e}")
            return False
    
    def delete_certification(self, cert_id):
        """Delete certification entry"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('DELETE FROM certifications WHERE id=?', (cert_id,))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error deleting certification: {e}")
            return False
    
    # Target Position Operations
    def save_target_position(self, data):
        """Save or update target position"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Check if record exists
            cursor.execute('SELECT id FROM target_position LIMIT 1')
            existing = cursor.fetchone()
            
            if existing:
                # Update existing
                cursor.execute('''
                    UPDATE target_position 
                    SET target_role=?, target_company=?, updated_at=CURRENT_TIMESTAMP
                    WHERE id=?
                ''', (data['target_role'], data['target_company'], existing[0]))
            else:
                # Insert new
                cursor.execute('''
                    INSERT INTO target_position (target_role, target_company)
                    VALUES (?, ?)
                ''', (data['target_role'], data['target_company']))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error saving target position: {e}")
            return False
    
    def get_target_position(self):
        """Retrieve target position"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('SELECT target_role, target_company FROM target_position LIMIT 1')
            row = cursor.fetchone()
            conn.close()
            
            if row:
                return {
                    'target_role': row['target_role'],
                    'target_company': row['target_company']
                }
            return {'target_role': '', 'target_company': ''}
        except Exception as e:
            print(f"Error retrieving target position: {e}")
            return {'target_role': '', 'target_company': ''}
    
    # Utility Operations
    def clear_all_data(self):
        """Clear all user data from database"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM personal_info')
            cursor.execute('DELETE FROM education')
            cursor.execute('DELETE FROM skills')
            cursor.execute('DELETE FROM experience')
            cursor.execute('DELETE FROM projects')
            cursor.execute('DELETE FROM certifications')
            cursor.execute('DELETE FROM target_position')
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error clearing data: {e}")
            return False
    
    def get_all_data(self):
        """Retrieve all user data as a dictionary"""
        try:
            return {
                'personal': self.get_personal_info(),
                'education': self.get_all_education(),
                'skills': {
                    'technical': self.get_skills('technical'),
                    'soft': self.get_skills('soft')
                },
                'experience': self.get_all_experience(),
                'projects': self.get_all_projects(),
                'certifications': self.get_all_certifications(),
                'target_position': self.get_target_position()
            }
        except Exception as e:
            print(f"Error retrieving all data: {e}")
            return {
                'personal': {},
                'education': [],
                'skills': {'technical': [], 'soft': []},
                'experience': [],
                'projects': [],
                'certifications': [],
                'target_position': {'target_role': '', 'target_company': ''}
            }
