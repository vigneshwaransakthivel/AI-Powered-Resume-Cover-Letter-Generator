"""
User Input Module
Handles collection and validation of user information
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


def collect_personal_info():
    """Collect personal information from user"""
    st.markdown("## Personal Information")
    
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
    
    if st.button("Save Personal Information", key="save_personal"):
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
            # Update session state only if save succeeded
            st.session_state.user_data['personal'] = personal_data
            st.success("Personal information saved to database!")
        else:
            st.error("Failed to save personal information. Please try again.")


def collect_education():
    """Collect educational background"""
    st.markdown("## Education")
    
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
    
    if st.button("Add Education Entry", key="add_education"):
        if degree and institution and field and graduation_year:
            new_education = {
                'degree': degree,
                'institution': institution,
                'field': field,
                'graduation_year': graduation_year,
                'gpa': gpa if gpa else 'N/A'
            }
            
            # Save to database
            if db.add_education(new_education):
                # Update session state only if save succeeded
                st.session_state.user_data['education'].append(new_education)
                st.success("Education entry added and saved to database!")
                st.rerun()
            else:
                st.error("Failed to save education entry. Please try again.")
        else:
            st.error("Please fill in all required fields (Degree, Institution, Field, Year)")
    
    if st.session_state.user_data['education']:
        st.markdown("### Education Entries")
        for idx, edu in enumerate(st.session_state.user_data['education']):
            with st.expander(f"{edu['degree']} from {edu['institution']} ({edu['graduation_year']})"):
                st.write(f"**Field of Study:** {edu['field']}")
                st.write(f"**GPA:** {edu['gpa']}")
                if st.button("Remove", key=f"remove_edu_{idx}"):
                    edu_id = edu.get('id')
                    if edu_id:
                        if db.delete_education(edu_id):
                            st.session_state.user_data['education'].pop(idx)
                            st.success("Education entry removed and deleted from database!")
                            st.rerun()
                        else:
                            st.error("Failed to delete education entry. Please try again.")
                    else:
                        st.session_state.user_data['education'].pop(idx)
                        st.rerun()


def collect_skills():
    """Collect technical and soft skills"""
    st.markdown("## Skills")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Technical Skills")
        tech_skill = st.text_input(
            "Add a technical skill",
            placeholder="e.g., Python, Java, React",
            key="tech_skill_input"
        )
        if st.button("Add Technical Skill", key="add_tech_skill"):
            if tech_skill and tech_skill not in st.session_state.user_data['skills']['technical']:
                # Save to database
                if db.add_skill(tech_skill, 'technical'):
                    st.session_state.user_data['skills']['technical'].append(tech_skill)
                    st.success(f"Added: {tech_skill} (saved to database)")
                    st.rerun()
                else:
                    st.warning("Skill already exists in database")
            elif tech_skill in st.session_state.user_data['skills']['technical']:
                st.warning("This skill is already added")
        
        if st.session_state.user_data['skills']['technical']:
            st.write("**Current Technical Skills:**")
            # Reload from database to get IDs
            db_skills = db.get_skills('technical')
            for db_skill in db_skills:
                col_skill, col_remove = st.columns([0.8, 0.2])
                with col_skill:
                    st.write(f"• {db_skill['skill_name']}")
                with col_remove:
                    if st.button("Remove", key=f"remove_tech_{db_skill['id']}"):
                        db.delete_skill(db_skill['id'])
                        st.session_state.user_data['skills']['technical'].remove(db_skill['skill_name'])
                        st.success("Skill removed from database!")
                        st.rerun()
    
    with col2:
        st.markdown("### Soft Skills")
        soft_skill = st.text_input(
            "Add a soft skill",
            placeholder="e.g., Leadership, Communication",
            key="soft_skill_input"
        )
        if st.button("Add Soft Skill", key="add_soft_skill"):
            if soft_skill and soft_skill not in st.session_state.user_data['skills']['soft']:
                # Save to database
                if db.add_skill(soft_skill, 'soft'):
                    st.session_state.user_data['skills']['soft'].append(soft_skill)
                    st.success(f"Added: {soft_skill} (saved to database)")
                    st.rerun()
                else:
                    st.warning("Skill already exists in database")
            elif soft_skill in st.session_state.user_data['skills']['soft']:
                st.warning("This skill is already added")
        
        if st.session_state.user_data['skills']['soft']:
            st.write("**Current Soft Skills:**")
            # Reload from database to get IDs
            db_skills = db.get_skills('soft')
            for db_skill in db_skills:
                col_skill, col_remove = st.columns([0.8, 0.2])
                with col_skill:
                    st.write(f"• {db_skill['skill_name']}")
                with col_remove:
                    if st.button("Remove", key=f"remove_soft_{db_skill['id']}"):
                        db.delete_skill(db_skill['id'])
                        st.session_state.user_data['skills']['soft'].remove(db_skill['skill_name'])
                        st.success("Skill removed from database!")
                        st.rerun()


def collect_experience():
    """Collect work experience and internships"""
    st.markdown("## Experience")
    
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
    
    if st.button("Add Experience Entry", key="add_experience"):
        if job_title and company and start_date and end_date and description:
            new_experience = {
                'job_title': job_title,
                'company': company,
                'start_date': start_date,
                'end_date': end_date,
                'description': description
            }
            
            # Save to database
            if db.add_experience(new_experience):
                # Update session state only if save succeeded
                st.session_state.user_data['experience'].append(new_experience)
                st.success("Experience entry added and saved to database!")
                st.rerun()
            else:
                st.error("Failed to save experience entry. Please try again.")
        else:
            st.error("Please fill in all required fields")
    
    if st.session_state.user_data['experience']:
        st.markdown("### Experience Entries")
        for idx, exp in enumerate(st.session_state.user_data['experience']):
            with st.expander(f"{exp['job_title']} at {exp['company']} ({exp['start_date']} - {exp['end_date']})"):
                st.write(f"**Description:**\n{exp['description']}")
                if st.button("Remove", key=f"remove_exp_{idx}"):
                    exp_id = exp.get('id')
                    if exp_id:
                        if db.delete_experience(exp_id):
                            st.session_state.user_data['experience'].pop(idx)
                            st.success("Experience entry removed and deleted from database!")
                            st.rerun()
                        else:
                            st.error("Failed to delete experience entry. Please try again.")
                    else:
                        st.session_state.user_data['experience'].pop(idx)
                        st.rerun()


def collect_projects():
    """Collect projects and descriptions"""
    st.markdown("## Projects")
    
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
    
    if st.button("Add Project", key="add_project"):
        if project_name and technologies and description:
            new_project = {
                'name': project_name,
                'technologies': technologies,
                'description': description,
                'link': project_link if project_link else 'N/A'
            }
            
            # Save to database
            if db.add_project(new_project):
                # Update session state only if save succeeded
                st.session_state.user_data['projects'].append(new_project)
                st.success("Project added and saved to database!")
                st.rerun()
            else:
                st.error("Failed to save project. Please try again.")
        else:
            st.error("Please fill in project name, technologies, and description")
    
    if st.session_state.user_data['projects']:
        st.markdown("### Projects")
        for idx, proj in enumerate(st.session_state.user_data['projects']):
            with st.expander(f"{proj['name']} - {proj['technologies']}"):
                st.write(f"**Description:**\n{proj['description']}")
                st.write(f"**Link:** {proj['link']}")
                if st.button("Remove", key=f"remove_proj_{idx}"):
                    proj_id = proj.get('id')
                    if proj_id:
                        if db.delete_project(proj_id):
                            st.session_state.user_data['projects'].pop(idx)
                            st.success("Project removed and deleted from database!")
                            st.rerun()
                        else:
                            st.error("Failed to delete project. Please try again.")
                    else:
                        st.session_state.user_data['projects'].pop(idx)
                        st.rerun()


def collect_certifications():
    """Collect certifications and achievements"""
    st.markdown("## Certifications & Achievements")
    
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
    
    if st.button("Add Certification", key="add_certification"):
        if cert_name and issuer and issue_date:
            new_cert = {
                'name': cert_name,
                'issuer': issuer,
                'date': issue_date,
                'link': cert_link if cert_link else 'N/A'
            }
            
            # Save to database
            if db.add_certification(new_cert):
                # Update session state only if save succeeded
                st.session_state.user_data['certifications'].append(new_cert)
                st.success("Certification added and saved to database!")
                st.rerun()
            else:
                st.error("Failed to save certification. Please try again.")
        else:
            st.error("Please fill in certification name, issuer, and date")
    
    if st.session_state.user_data['certifications']:
        st.markdown("### Certifications & Achievements")
        for idx, cert in enumerate(st.session_state.user_data['certifications']):
            with st.expander(f"{cert['name']} - {cert['issuer']} ({cert['date']})"):
                st.write(f"**Link:** {cert['link']}")
                if st.button("Remove", key=f"remove_cert_{idx}"):
                    cert_id = cert.get('id')
                    if cert_id:
                        if db.delete_certification(cert_id):
                            st.session_state.user_data['certifications'].pop(idx)
                            st.success("Certification removed and deleted from database!")
                            st.rerun()
                        else:
                            st.error("Failed to delete certification. Please try again.")
                    else:
                        st.session_state.user_data['certifications'].pop(idx)
                        st.rerun()


def collect_target_role():
    """Collect target job role and company"""
    st.markdown("## Target Position")
    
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
    
    if st.button("Save Target Position", key="save_target"):
        if target_role:
            target_data = {
                'target_role': target_role,
                'target_company': target_company
            }
            
            # Save to database
            if db.save_target_position(target_data):
                # Update session state only if save succeeded
                st.session_state.user_data['target_role'] = target_role
                st.session_state.user_data['target_company'] = target_company
                st.success("Target position saved to database!")
            else:
                st.error("Failed to save target position. Please try again.")
        else:
            st.error("Please enter a target job role")
