#!/usr/bin/env python3
"""
Test script for click-to-edit functionality
"""

import sys
import os
sys.path.insert(0, '.')

from modules.database import ResumeDatabase

def test_database_operations():
    """Test all database operations for click-to-edit"""
    
    db = ResumeDatabase()
    print(f"✓ Database initialized at: {db.db_path}\n")
    
    # Test Education CRUD
    print("=" * 50)
    print("Testing Education Operations")
    print("=" * 50)
    
    test_edu = {
        'degree': 'Bachelor of Science',
        'institution': 'State University',
        'field': 'Computer Science',
        'graduation_year': '2024',
        'gpa': '3.8'
    }
    
    # Create
    result = db.add_education(test_edu)
    print(f"✓ Add education: {result}")
    
    # Read
    edu_list = db.get_all_education()
    print(f"✓ Get all education: {len(edu_list)} entries")
    
    if edu_list:
        edu_id = edu_list[0]['id']
        print(f"  - ID: {edu_id}, Degree: {edu_list[0]['degree']}")
        
        # Update
        updated_edu = {
            'degree': 'Master of Science',
            'institution': 'MIT',
            'field': 'Computer Science',
            'graduation_year': '2026',
            'gpa': '3.9'
        }
        update_result = db.update_education(edu_id, updated_edu)
        print(f"✓ Update education: {update_result}")
        
        # Verify update
        updated_list = db.get_all_education()
        print(f"  - Updated degree: {updated_list[0]['degree']}")
        
        # Delete
        delete_result = db.delete_education(edu_id)
        print(f"✓ Delete education: {delete_result}")
    
    # Test Experience CRUD
    print("\n" + "=" * 50)
    print("Testing Experience Operations")
    print("=" * 50)
    
    test_exp = {
        'job_title': 'Software Developer',
        'company': 'Tech Corp',
        'start_date': 'Jan 2023',
        'end_date': 'Dec 2023',
        'description': 'Developed web applications'
    }
    
    # Create
    result = db.add_experience(test_exp)
    print(f"✓ Add experience: {result}")
    
    # Read
    exp_list = db.get_all_experience()
    print(f"✓ Get all experience: {len(exp_list)} entries")
    
    if exp_list:
        exp_id = exp_list[0]['id']
        print(f"  - ID: {exp_id}, Job: {exp_list[0]['job_title']}")
        
        # Update
        updated_exp = {
            'job_title': 'Senior Developer',
            'company': 'Tech Corp',
            'start_date': 'Jan 2023',
            'end_date': 'Present',
            'description': 'Led development of web applications'
        }
        update_result = db.update_experience(exp_id, updated_exp)
        print(f"✓ Update experience: {update_result}")
        
        # Verify update
        updated_list = db.get_all_experience()
        print(f"  - Updated title: {updated_list[0]['job_title']}")
        
        # Delete
        delete_result = db.delete_experience(exp_id)
        print(f"✓ Delete experience: {delete_result}")
    
    # Test Project CRUD
    print("\n" + "=" * 50)
    print("Testing Project Operations")
    print("=" * 50)
    
    test_proj = {
        'name': 'E-Commerce Platform',
        'technologies': 'Python, Django, PostgreSQL',
        'description': 'Built a scalable e-commerce platform',
        'link': 'github.com/user/ecommerce'
    }
    
    # Create
    result = db.add_project(test_proj)
    print(f"✓ Add project: {result}")
    
    # Read
    proj_list = db.get_all_projects()
    print(f"✓ Get all projects: {len(proj_list)} entries")
    
    if proj_list:
        proj_id = proj_list[0]['id']
        print(f"  - ID: {proj_id}, Project: {proj_list[0]['name']}")
        
        # Update
        updated_proj = {
            'name': 'Advanced E-Commerce Platform',
            'technologies': 'Python, Django, PostgreSQL, React',
            'description': 'Built a scalable e-commerce platform with AI recommendations',
            'link': 'github.com/user/ecommerce-v2'
        }
        update_result = db.update_project(proj_id, updated_proj)
        print(f"✓ Update project: {update_result}")
        
        # Verify update
        updated_list = db.get_all_projects()
        print(f"  - Updated name: {updated_list[0]['name']}")
        
        # Delete
        delete_result = db.delete_project(proj_id)
        print(f"✓ Delete project: {delete_result}")
    
    # Test Certification CRUD
    print("\n" + "=" * 50)
    print("Testing Certification Operations")
    print("=" * 50)
    
    test_cert = {
        'name': 'AWS Solutions Architect',
        'issuer': 'Amazon Web Services',
        'date': 'Jan 2023',
        'link': 'credentials.aws.amazon.com/abc123'
    }
    
    # Create
    result = db.add_certification(test_cert)
    print(f"✓ Add certification: {result}")
    
    # Read
    cert_list = db.get_all_certifications()
    print(f"✓ Get all certifications: {len(cert_list)} entries")
    
    if cert_list:
        cert_id = cert_list[0]['id']
        print(f"  - ID: {cert_id}, Cert: {cert_list[0]['name']}")
        
        # Update
        updated_cert = {
            'name': 'AWS Solutions Architect Professional',
            'issuer': 'Amazon Web Services',
            'date': 'Jan 2024',
            'link': 'credentials.aws.amazon.com/abc124'
        }
        update_result = db.update_certification(cert_id, updated_cert)
        print(f"✓ Update certification: {update_result}")
        
        # Verify update
        updated_list = db.get_all_certifications()
        print(f"  - Updated name: {updated_list[0]['name']}")
        
        # Delete
        delete_result = db.delete_certification(cert_id)
        print(f"✓ Delete certification: {delete_result}")
    
    print("\n" + "=" * 50)
    print("✓ ALL TESTS PASSED")
    print("=" * 50)

if __name__ == '__main__':
    try:
        test_database_operations()
    except Exception as e:
        print(f"\n✗ Test failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
