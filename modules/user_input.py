"""
User Input Module
Handles collection and validation of user information with click-to-edit functionality
"""

import streamlit as st
from modules.database import ResumeDatabase

# Initialize database
db = ResumeDatabase()


def initialize_session_state():
    """Initialize all session state variables for user data"""
    if 'user_data' not in st.session_state:
        # Load from database
        db_data = db.get_all_data()
        
        # Convert database skill lists to lists of skill names
        technical_skills = [skill['skill_name'] for skill in db_data['skills']['technical']]
        soft_skills = [skill['skill_name'] for skill in db_data['skills']['soft']]
        
        # Convert education list to match old format
        education_list = []
        for edu in db_data['education']:
            education_list.append({
                'id': edu['id'],
                'degree': edu['degree'],
                'institution': edu['institution'],
                'field': edu['field'],
                'graduation_year': edu['graduation_year'],
                'gpa': edu['gpa']
            })
        
        # Convert experience list
        experience_list = []
        for exp in db_data['experience']:
            experience_list.append({
                'id': exp['id'],
                'job_title': exp['job_title'],
                'company': exp['company'],
                'start_date': exp['start_date'],
                'end_date': exp['end_date'],
                'description': exp['description']
            })
        
        # Convert projects list
        projects_list = []
        for proj in db_data['projects']:
            projects_list.append({
                'id': proj['id'],
                'name': proj['name'],
                'technologies': proj['technologies'],
                'description': proj['description'],
                'link': proj['link']
            })
        
        # Convert certifications list
        certs_list = []
        for cert in db_data['certifications']:
            certs_list.append({
                'id': cert['id'],
                'name': cert['name'],
                'issuer': cert['issuer'],
                'date': cert['date'],
                'link': cert['link']
            })
        
        st.session_state.user_data = {
            'personal': db_data['personal'],
            'education': education_list,
            'skills': {'technical': technical_skills, 'soft': soft_skills},
            'experience': experience_list,
            'projects': projects_list,
            'certifications': certs_list,
            'target_role': db_data['target_position'].get('target_role', ''),
            'target_company': db_data['target_position'].get('target_company', '')
        }
    
    # Initialize edit state tracking for each section
    if 'edit_mode_personal' not in st.session_state:
        st.session_state.edit_mode_personal = False
        st.session_state.editing_id_personal = None
    
    if 'edit_mode_education' not in st.session_state:
        st.session_state.edit_mode_education = False
        st.session_state.editing_id_education = None
    
    if 'edit_mode_tech_skills' not in st.session_state:
        st.session_state.edit_mode_tech_skills = False
        st.session_state.editing_id_tech_skills = None
    
    if 'edit_mode_soft_skills' not in st.session_state:
        st.session_state.edit_mode_soft_skills = False
        st.session_state.editing_id_soft_skills = None
    
    if 'edit_mode_experience' not in st.session_state:
        st.session_state.edit_mode_experience = False
        st.session_state.editing_id_experience = None
    
    if 'edit_mode_projects' not in st.session_state:
        st.session_state.edit_mode_projects = False
        st.session_state.editing_id_projects = None
    
    if 'edit_mode_certifications' not in st.session_state:
        st.session_state.edit_mode_certifications = False
        st.session_state.editing_id_certifications = None
    
    if 'edit_mode_target' not in st.session_state:
        st.session_state.edit_mode_target = False
        st.session_state.editing_id_target = None


def collect_personal_info():
    """Collect personal information from user with click-to-edit"""
    st.markdown("## Personal Information")
    
    # Initialize edit state if needed
    if 'edit_mode_personal' not in st.session_state:
        st.session_state.edit_mode_personal = False
        st.session_state.editing_id_personal = None
    
    col1, col2 = st.columns(2)
    
    with col1:
        name = st.text_input(
            "Full Name",
            value=st.session_state.user_data['personal'].get('name', ''),
            key="personal_name"
        )
        email = st.text_input(
            "Email Address",
            value=st.session_state.user_data['personal'].get('email', ''),
            key="personal_email"
        )
        phone = st.text_input(
            "Phone Number",
            value=st.session_state.user_data['personal'].get('phone', ''),
            key="personal_phone"
        )
    
    with col2:
        location = st.text_input(
            "Location (City, Country)",
            value=st.session_state.user_data['personal'].get('location', ''),
            key="personal_location"
        )
        linkedin = st.text_input(
            "LinkedIn Profile (Optional)",
            value=st.session_state.user_data['personal'].get('linkedin', ''),
            key="personal_linkedin"
        )
        portfolio = st.text_input(
            "Portfolio/Website (Optional)",
            value=st.session_state.user_data['personal'].get('portfolio', ''),
            key="personal_portfolio"
        )
    
    # Button row
    col_btn1, col_btn2 = st.columns(2)
    
    with col_btn1:
        button_label = "Update Personal Information" if st.session_state.edit_mode_personal else "Save Personal Information"
        if st.button(button_label, key="save_personal"):
            personal_data = {
                'name': name,
                'email': email,
                'phone': phone,
                'location': location,
                'linkedin': linkedin,
                'portfolio': portfolio
            }
            
            # Save to database
            if db.save_personal_info(personal_data):
                st.session_state.user_data['personal'] = personal_data
                st.session_state.edit_mode_personal = False
                st.session_state.editing_id_personal = None
                st.success("Personal information saved to database!")
                st.rerun()
            else:
                st.error("Failed to save personal information. Please try again.")
    
    with col_btn2:
        if st.session_state.edit_mode_personal:
            if st.button("Cancel Edit", key="cancel_personal"):
                st.session_state.edit_mode_personal = False
                st.session_state.editing_id_personal = None
                st.session_state.user_data['personal'] = {}
                st.rerun()


def collect_education():
    """Collect educational background with click-to-edit"""
    st.markdown("## Education")
    
    # Initialize edit state if needed
    if 'edit_mode_education' not in st.session_state:
        st.session_state.edit_mode_education = False
        st.session_state.editing_id_education = None
    
    col1, col2 = st.columns(2)
    
    with col1:
        degree = st.text_input(
            "Degree/Qualification",
            placeholder="e.g., Bachelor of Science",
            key="edu_degree"
        )
        institution = st.text_input(
            "Institution Name",
            placeholder="e.g., XYZ University",
            key="edu_institution"
        )
    
    with col2:
        field = st.text_input(
            "Field of Study",
            placeholder="e.g., Computer Science",
            key="edu_field"
        )
        graduation_year = st.text_input(
            "Graduation Year",
            placeholder="e.g., 2023",
            key="edu_year"
        )
    
    gpa = st.text_input(
        "GPA (Optional)",
        placeholder="e.g., 3.8/4.0",
        key="edu_gpa"
    )
    
    # Button row
    col_btn1, col_btn2 = st.columns(2)
    
    with col_btn1:
        button_label = "Update Education" if st.session_state.edit_mode_education else "Add Education Entry"
        if st.button(button_label, key="add_education"):
            if degree and institution and field and graduation_year:
                new_education = {
                    'degree': degree,
                    'institution': institution,
                    'field': field,
                    'graduation_year': graduation_year,
                    'gpa': gpa if gpa else 'N/A'
                }
                
                if st.session_state.edit_mode_education:
                    # Update existing
                    if db.update_education(st.session_state.editing_id_education, new_education):
                        # Update in session
                        for idx, edu in enumerate(st.session_state.user_data['education']):
                            if edu['id'] == st.session_state.editing_id_education:
                                edu.update(new_education)
                                break
                        st.session_state.edit_mode_education = False
                        st.session_state.editing_id_education = None
                        st.success("Education entry updated!")
                        st.rerun()
                    else:
                        st.error("Failed to update education entry. Please try again.")
                else:
                    # Add new
                    if db.add_education(new_education):
                        st.session_state.user_data['education'].append(new_education)
                        st.success("Education entry added and saved to database!")
                        st.rerun()
                    else:
                        st.error("Failed to save education entry. Please try again.")
            else:
                st.error("Please fill in all required fields (Degree, Institution, Field, Year)")
    
    with col_btn2:
        if st.session_state.edit_mode_education:
            if st.button("Cancel Edit", key="cancel_education"):
                st.session_state.edit_mode_education = False
                st.session_state.editing_id_education = None
                st.rerun()
    
    # Display saved entries
    if st.session_state.user_data['education']:
        st.markdown("### Saved Education Entries")
        for edu in st.session_state.user_data['education']:
            col_entry, col_actions = st.columns([0.75, 0.25])
            
            with col_entry:
                st.write(f"**{edu['degree']}** from {edu['institution']} ({edu['graduation_year']})")
                st.caption(f"{edu['field']} | GPA: {edu['gpa']}")
            
            with col_actions:
                col_edit, col_delete = st.columns(2)
                with col_edit:
                    if st.button(":material/edit:", key=f"edit_edu_{edu['id']}", use_container_width=True, help="Edit this education entry"):
                        st.session_state.edit_mode_education = True
                        st.session_state.editing_id_education = edu['id']
                        st.rerun()
                
                with col_delete:
                    if st.button(":material/delete:", key=f"delete_edu_{edu['id']}", use_container_width=True, help="Delete this education entry"):
                        if db.delete_education(edu['id']):
                            st.session_state.user_data['education'] = [
                                e for e in st.session_state.user_data['education'] if e['id'] != edu['id']
                            ]
                            st.success("Education entry deleted!")
                            st.rerun()
                        else:
                            st.error("Failed to delete education entry.")


def collect_skills():
    """Collect technical and soft skills with click-to-edit"""
    st.markdown("## Skills")
    
    # Initialize edit state if needed
    if 'edit_mode_tech_skills' not in st.session_state:
        st.session_state.edit_mode_tech_skills = False
        st.session_state.editing_id_tech_skills = None
    
    if 'edit_mode_soft_skills' not in st.session_state:
        st.session_state.edit_mode_soft_skills = False
        st.session_state.editing_id_soft_skills = None
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Technical Skills")
        
        # Input field
        tech_skill = st.text_input(
            "Add a technical skill",
            placeholder="e.g., Python, Java, React",
            key="tech_skill_input"
        )
        
        # Button row
        col_btn1, col_btn2 = st.columns(2)
        
        with col_btn1:
            button_label = "Update Technical Skill" if st.session_state.edit_mode_tech_skills else "Add Technical Skill"
            if st.button(button_label, key="add_tech_skill"):
                if tech_skill:
                    if st.session_state.edit_mode_tech_skills:
                        # Update existing
                        if db.update_skill(st.session_state.editing_id_tech_skills, tech_skill, 'technical'):
                            # Update in session
                            for idx, skill in enumerate(st.session_state.user_data['skills']['technical']):
                                # Find the old skill by ID and replace it
                                db_skills = db.get_skills('technical')
                                for db_skill in db_skills:
                                    if db_skill['id'] == st.session_state.editing_id_tech_skills:
                                        st.session_state.user_data['skills']['technical'][idx] = tech_skill
                                        break
                                break
                            st.session_state.edit_mode_tech_skills = False
                            st.session_state.editing_id_tech_skills = None
                            st.success("Technical skill updated!")
                            st.rerun()
                        else:
                            st.error("Skill name already exists. Please use a different name.")
                    else:
                        # Add new
                        if db.add_skill(tech_skill, 'technical'):
                            st.session_state.user_data['skills']['technical'].append(tech_skill)
                            st.success(f"Added: {tech_skill} (saved to database)")
                            st.rerun()
                        else:
                            st.warning("This skill already exists in database")
                else:
                    st.error("Please enter a skill name")
        
        with col_btn2:
            if st.session_state.edit_mode_tech_skills:
                if st.button("Cancel Edit", key="cancel_tech_skill"):
                    st.session_state.edit_mode_tech_skills = False
                    st.session_state.editing_id_tech_skills = None
                    st.rerun()
        
        # Display saved entries
        if st.session_state.user_data['skills']['technical']:
            st.write("**Saved Technical Skills:**")
            # Reload from database to get IDs
            db_skills = db.get_skills('technical')
            for db_skill in db_skills:
                col_entry, col_actions = st.columns([0.75, 0.25])
                
                with col_entry:
                    st.write(db_skill['skill_name'])
                
                with col_actions:
                    col_edit, col_delete = st.columns(2)
                    with col_edit:
                        if st.button(":material/edit:", key=f"edit_tech_{db_skill['id']}", use_container_width=True, help="Edit this technical skill"):
                            st.session_state.edit_mode_tech_skills = True
                            st.session_state.editing_id_tech_skills = db_skill['id']
                            st.rerun()
                    with col_delete:
                        if st.button(":material/delete:", key=f"delete_tech_{db_skill['id']}", use_container_width=True, help="Delete this technical skill"):
                            if db.delete_skill(db_skill['id']):
                                st.session_state.user_data['skills']['technical'].remove(db_skill['skill_name'])
                                st.success("Technical skill removed from database!")
                                st.rerun()
                            else:
                                st.error("Failed to delete skill.")
    
    with col2:
        st.markdown("### Soft Skills")
        
        # Input field
        soft_skill = st.text_input(
            "Add a soft skill",
            placeholder="e.g., Leadership, Communication",
            key="soft_skill_input"
        )
        
        # Button row
        col_btn1, col_btn2 = st.columns(2)
        
        with col_btn1:
            button_label = "Update Soft Skill" if st.session_state.edit_mode_soft_skills else "Add Soft Skill"
            if st.button(button_label, key="add_soft_skill"):
                if soft_skill:
                    if st.session_state.edit_mode_soft_skills:
                        # Update existing
                        if db.update_skill(st.session_state.editing_id_soft_skills, soft_skill, 'soft'):
                            # Update in session
                            for idx, skill in enumerate(st.session_state.user_data['skills']['soft']):
                                # Find the old skill by ID and replace it
                                db_skills = db.get_skills('soft')
                                for db_skill in db_skills:
                                    if db_skill['id'] == st.session_state.editing_id_soft_skills:
                                        st.session_state.user_data['skills']['soft'][idx] = soft_skill
                                        break
                                break
                            st.session_state.edit_mode_soft_skills = False
                            st.session_state.editing_id_soft_skills = None
                            st.success("Soft skill updated!")
                            st.rerun()
                        else:
                            st.error("Skill name already exists. Please use a different name.")
                    else:
                        # Add new
                        if db.add_skill(soft_skill, 'soft'):
                            st.session_state.user_data['skills']['soft'].append(soft_skill)
                            st.success(f"Added: {soft_skill} (saved to database)")
                            st.rerun()
                        else:
                            st.warning("This skill already exists in database")
                else:
                    st.error("Please enter a skill name")
        
        with col_btn2:
            if st.session_state.edit_mode_soft_skills:
                if st.button("Cancel Edit", key="cancel_soft_skill"):
                    st.session_state.edit_mode_soft_skills = False
                    st.session_state.editing_id_soft_skills = None
                    st.rerun()
        
        # Display saved entries
        if st.session_state.user_data['skills']['soft']:
            st.write("**Saved Soft Skills:**")
            # Reload from database to get IDs
            db_skills = db.get_skills('soft')
            for db_skill in db_skills:
                col_entry, col_actions = st.columns([0.75, 0.25])
                
                with col_entry:
                    st.write(db_skill['skill_name'])
                
                with col_actions:
                    col_edit, col_delete = st.columns(2)
                    with col_edit:
                        if st.button(":material/edit:", key=f"edit_soft_{db_skill['id']}", use_container_width=True, help="Edit this soft skill"):
                            st.session_state.edit_mode_soft_skills = True
                            st.session_state.editing_id_soft_skills = db_skill['id']
                            st.rerun()
                    with col_delete:
                        if st.button(":material/delete:", key=f"delete_soft_{db_skill['id']}", use_container_width=True, help="Delete this soft skill"):
                            if db.delete_skill(db_skill['id']):
                                st.session_state.user_data['skills']['soft'].remove(db_skill['skill_name'])
                                st.success("Soft skill removed from database!")
                                st.rerun()
                            else:
                                st.error("Failed to delete skill.")


def collect_experience():
    """Collect work experience and internships with click-to-edit"""
    st.markdown("## Experience")
    
    # Initialize edit state if needed
    if 'edit_mode_experience' not in st.session_state:
        st.session_state.edit_mode_experience = False
        st.session_state.editing_id_experience = None
    
    col1, col2 = st.columns(2)
    
    with col1:
        job_title = st.text_input(
            "Job Title",
            placeholder="e.g., Software Developer",
            key="exp_title"
        )
        company = st.text_input(
            "Company Name",
            placeholder="e.g., Tech Corporation",
            key="exp_company"
        )
    
    with col2:
        start_date = st.text_input(
            "Start Date",
            placeholder="e.g., Jan 2022",
            key="exp_start"
        )
        end_date = st.text_input(
            "End Date",
            placeholder="e.g., Dec 2023 or Present",
            key="exp_end"
        )
    
    description = st.text_area(
        "Job Description/Responsibilities",
        placeholder="Describe your key responsibilities and achievements",
        key="exp_description",
        height=100
    )
    
    # Button row
    col_btn1, col_btn2 = st.columns(2)
    
    with col_btn1:
        button_label = "Update Experience" if st.session_state.edit_mode_experience else "Add Experience Entry"
        if st.button(button_label, key="add_experience"):
            if job_title and company and start_date and end_date and description:
                new_experience = {
                    'job_title': job_title,
                    'company': company,
                    'start_date': start_date,
                    'end_date': end_date,
                    'description': description
                }
                
                if st.session_state.edit_mode_experience:
                    # Update existing
                    if db.update_experience(st.session_state.editing_id_experience, new_experience):
                        # Update in session
                        for idx, exp in enumerate(st.session_state.user_data['experience']):
                            if exp['id'] == st.session_state.editing_id_experience:
                                exp.update(new_experience)
                                break
                        st.session_state.edit_mode_experience = False
                        st.session_state.editing_id_experience = None
                        st.success("Experience entry updated!")
                        st.rerun()
                    else:
                        st.error("Failed to update experience entry. Please try again.")
                else:
                    # Add new
                    if db.add_experience(new_experience):
                        st.session_state.user_data['experience'].append(new_experience)
                        st.success("Experience entry added and saved to database!")
                        st.rerun()
                    else:
                        st.error("Failed to save experience entry. Please try again.")
            else:
                st.error("Please fill in all required fields")
    
    with col_btn2:
        if st.session_state.edit_mode_experience:
            if st.button("Cancel Edit", key="cancel_experience"):
                st.session_state.edit_mode_experience = False
                st.session_state.editing_id_experience = None
                st.rerun()
    
    # Display saved entries
    if st.session_state.user_data['experience']:
        st.markdown("### Saved Experience Entries")
        for exp in st.session_state.user_data['experience']:
            col_entry, col_actions = st.columns([0.75, 0.25])
            
            with col_entry:
                st.write(f"**{exp['job_title']}** at {exp['company']}")
                st.caption(f"{exp['start_date']} - {exp['end_date']}")
                st.write(exp['description'][:100] + "..." if len(exp['description']) > 100 else exp['description'])
            
            with col_actions:
                col_edit, col_delete = st.columns(2)
                with col_edit:
                    if st.button(":material/edit:", key=f"edit_exp_{exp['id']}", use_container_width=True, help="Edit this experience entry"):
                        st.session_state.edit_mode_experience = True
                        st.session_state.editing_id_experience = exp['id']
                        st.rerun()
                
                with col_delete:
                    if st.button(":material/delete:", key=f"delete_exp_{exp['id']}", use_container_width=True, help="Delete this experience entry"):
                        if db.delete_experience(exp['id']):
                            st.session_state.user_data['experience'] = [
                                e for e in st.session_state.user_data['experience'] if e['id'] != exp['id']
                            ]
                            st.success("Experience entry deleted!")
                            st.rerun()
                        else:
                            st.error("Failed to delete experience entry.")


def collect_projects():
    """Collect projects and descriptions with click-to-edit"""
    st.markdown("## Projects")
    
    # Initialize edit state if needed
    if 'edit_mode_projects' not in st.session_state:
        st.session_state.edit_mode_projects = False
        st.session_state.editing_id_projects = None
    
    project_name = st.text_input(
        "Project Name",
        placeholder="e.g., E-Commerce Platform",
        key="proj_name"
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        technologies = st.text_input(
            "Technologies Used",
            placeholder="e.g., Python, Django, PostgreSQL",
            key="proj_tech"
        )
    
    with col2:
        project_link = st.text_input(
            "Project Link/Repository (Optional)",
            placeholder="e.g., github.com/username/project",
            key="proj_link"
        )
    
    description = st.text_area(
        "Project Description",
        placeholder="Describe your project and its impact",
        key="proj_description",
        height=100
    )
    
    # Button row
    col_btn1, col_btn2 = st.columns(2)
    
    with col_btn1:
        button_label = "Update Project" if st.session_state.edit_mode_projects else "Add Project"
        if st.button(button_label, key="add_project"):
            if project_name and technologies and description:
                new_project = {
                    'name': project_name,
                    'technologies': technologies,
                    'description': description,
                    'link': project_link if project_link else 'N/A'
                }
                
                if st.session_state.edit_mode_projects:
                    # Update existing
                    if db.update_project(st.session_state.editing_id_projects, new_project):
                        # Update in session
                        for idx, proj in enumerate(st.session_state.user_data['projects']):
                            if proj['id'] == st.session_state.editing_id_projects:
                                proj.update(new_project)
                                break
                        st.session_state.edit_mode_projects = False
                        st.session_state.editing_id_projects = None
                        st.success("Project updated!")
                        st.rerun()
                    else:
                        st.error("Failed to update project. Please try again.")
                else:
                    # Add new
                    if db.add_project(new_project):
                        st.session_state.user_data['projects'].append(new_project)
                        st.success("Project added and saved to database!")
                        st.rerun()
                    else:
                        st.error("Failed to save project. Please try again.")
            else:
                st.error("Please fill in project name, technologies, and description")
    
    with col_btn2:
        if st.session_state.edit_mode_projects:
            if st.button("Cancel Edit", key="cancel_projects"):
                st.session_state.edit_mode_projects = False
                st.session_state.editing_id_projects = None
                st.rerun()
    
    # Display saved entries
    if st.session_state.user_data['projects']:
        st.markdown("### Saved Projects")
        for proj in st.session_state.user_data['projects']:
            col_entry, col_actions = st.columns([0.75, 0.25])
            
            with col_entry:
                st.write(f"**{proj['name']}**")
                st.caption(f"Technologies: {proj['technologies']}")
                st.write(proj['description'][:100] + "..." if len(proj['description']) > 100 else proj['description'])
            
            with col_actions:
                col_edit, col_delete = st.columns(2)
                with col_edit:
                    if st.button(":material/edit:", key=f"edit_proj_{proj['id']}", use_container_width=True, help="Edit this project"):
                        st.session_state.edit_mode_projects = True
                        st.session_state.editing_id_projects = proj['id']
                        st.rerun()
                
                with col_delete:
                    if st.button(":material/delete:", key=f"delete_proj_{proj['id']}", use_container_width=True, help="Delete this project"):
                        if db.delete_project(proj['id']):
                            st.session_state.user_data['projects'] = [
                                p for p in st.session_state.user_data['projects'] if p['id'] != proj['id']
                            ]
                            st.success("Project deleted!")
                            st.rerun()
                        else:
                            st.error("Failed to delete project.")


def collect_certifications():
    """Collect certifications and achievements with click-to-edit"""
    st.markdown("## Certifications & Achievements")
    
    # Initialize edit state if needed
    if 'edit_mode_certifications' not in st.session_state:
        st.session_state.edit_mode_certifications = False
        st.session_state.editing_id_certifications = None
    
    col1, col2 = st.columns(2)
    
    with col1:
        cert_name = st.text_input(
            "Certification/Achievement Name",
            placeholder="e.g., AWS Solutions Architect",
            key="cert_name"
        )
        issuer = st.text_input(
            "Issuer/Organization",
            placeholder="e.g., Amazon Web Services",
            key="cert_issuer"
        )
    
    with col2:
        issue_date = st.text_input(
            "Date Obtained",
            placeholder="e.g., Jan 2023",
            key="cert_date"
        )
        cert_link = st.text_input(
            "Certificate Link (Optional)",
            placeholder="e.g., credentials.example.com/abc123",
            key="cert_link"
        )
    
    # Button row
    col_btn1, col_btn2 = st.columns(2)
    
    with col_btn1:
        button_label = "Update Certification" if st.session_state.edit_mode_certifications else "Add Certification"
        if st.button(button_label, key="add_certification"):
            if cert_name and issuer and issue_date:
                new_cert = {
                    'name': cert_name,
                    'issuer': issuer,
                    'date': issue_date,
                    'link': cert_link if cert_link else 'N/A'
                }
                
                if st.session_state.edit_mode_certifications:
                    # Update existing
                    if db.update_certification(st.session_state.editing_id_certifications, new_cert):
                        # Update in session
                        for idx, cert in enumerate(st.session_state.user_data['certifications']):
                            if cert['id'] == st.session_state.editing_id_certifications:
                                cert.update(new_cert)
                                break
                        st.session_state.edit_mode_certifications = False
                        st.session_state.editing_id_certifications = None
                        st.success("Certification updated!")
                        st.rerun()
                    else:
                        st.error("Failed to update certification. Please try again.")
                else:
                    # Add new
                    if db.add_certification(new_cert):
                        st.session_state.user_data['certifications'].append(new_cert)
                        st.success("Certification added and saved to database!")
                        st.rerun()
                    else:
                        st.error("Failed to save certification. Please try again.")
            else:
                st.error("Please fill in certification name, issuer, and date")
    
    with col_btn2:
        if st.session_state.edit_mode_certifications:
            if st.button("Cancel Edit", key="cancel_certifications"):
                st.session_state.edit_mode_certifications = False
                st.session_state.editing_id_certifications = None
                st.rerun()
    
    # Display saved entries
    if st.session_state.user_data['certifications']:
        st.markdown("### Saved Certifications & Achievements")
        for cert in st.session_state.user_data['certifications']:
            col_entry, col_actions = st.columns([0.75, 0.25])
            
            with col_entry:
                st.write(f"**{cert['name']}**")
                st.caption(f"{cert['issuer']} - {cert['date']}")
                if cert['link'] != 'N/A':
                    st.write(f"Link: {cert['link']}")
            
            with col_actions:
                col_edit, col_delete = st.columns(2)
                with col_edit:
                    if st.button(":material/edit:", key=f"edit_cert_{cert['id']}", use_container_width=True, help="Edit this certification"):
                        st.session_state.edit_mode_certifications = True
                        st.session_state.editing_id_certifications = cert['id']
                        st.rerun()
                
                with col_delete:
                    if st.button(":material/delete:", key=f"delete_cert_{cert['id']}", use_container_width=True, help="Delete this certification"):
                        if db.delete_certification(cert['id']):
                            st.session_state.user_data['certifications'] = [
                                c for c in st.session_state.user_data['certifications'] if c['id'] != cert['id']
                            ]
                            st.success("Certification deleted!")
                            st.rerun()
                        else:
                            st.error("Failed to delete certification.")


def collect_target_role():
    """Collect target job role and company with click-to-edit"""
    st.markdown("## Target Position")
    
    # Initialize edit state if needed
    if 'edit_mode_target' not in st.session_state:
        st.session_state.edit_mode_target = False
        st.session_state.editing_id_target = None
    
    col1, col2 = st.columns(2)
    
    with col1:
        target_role = st.text_input(
            "Target Job Role",
            value=st.session_state.user_data.get('target_role', ''),
            placeholder="e.g., Senior Software Engineer",
            key="target_role"
        )
    
    with col2:
        target_company = st.text_input(
            "Target Company (Optional)",
            value=st.session_state.user_data.get('target_company', ''),
            placeholder="e.g., Google",
            key="target_company"
        )
    
    # Button row
    col_btn1, col_btn2 = st.columns(2)
    
    with col_btn1:
        button_label = "Update Target Position" if st.session_state.edit_mode_target else "Save Target Position"
        if st.button(button_label, key="save_target"):
            if target_role:
                target_data = {
                    'target_role': target_role,
                    'target_company': target_company
                }
                
                # Save to database
                if db.save_target_position(target_data):
                    st.session_state.user_data['target_role'] = target_role
                    st.session_state.user_data['target_company'] = target_company
                    st.session_state.edit_mode_target = False
                    st.session_state.editing_id_target = None
                    st.success("Target position saved to database!")
                    st.rerun()
                else:
                    st.error("Failed to save target position. Please try again.")
            else:
                st.error("Please enter a target job role")
    
    with col_btn2:
        if st.session_state.edit_mode_target:
            if st.button("Cancel Edit", key="cancel_target"):
                st.session_state.edit_mode_target = False
                st.session_state.editing_id_target = None
                st.session_state.user_data['target_role'] = ''
                st.session_state.user_data['target_company'] = ''
                st.rerun()
