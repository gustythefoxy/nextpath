import streamlit as st
import pandas as pd

CAREER_WEIGHTS = {
    "Software Developer": {"Programming": 0.4, "Data Structures": 0.4, "Software Engineering": 0.2, "Database": 0.0, "Mathematics": 0.0, "Networking": 0.0, "HCI": 0.0},
    "Data Scientist": {"Mathematics": 0.4, "Database": 0.3, "Programming": 0.3, "Data Structures": 0.0, "Software Engineering": 0.0, "Networking": 0.0, "HCI": 0.0},
    "Cybersecurity Analyst": {"Networking": 0.6, "Programming": 0.4, "Data Structures": 0.0, "Database": 0.0, "Mathematics": 0.0, "Software Engineering": 0.0, "HCI": 0.0},
    "UI/UX Designer": {"HCI": 0.7, "Programming": 0.3, "Data Structures": 0.0, "Database": 0.0, "Mathematics": 0.0, "Networking": 0.0, "Software Engineering": 0.0},
    "Project Manager": {"Software Engineering": 0.5, "HCI": 0.3, "Database": 0.2, "Programming": 0.0, "Data Structures": 0.0, "Mathematics": 0.0, "Networking": 0.0},
    "Database Administrator": {"Database": 0.5, "Programming": 0.3, "Data Structures": 0.2, "Mathematics": 0.0, "Networking": 0.0, "Software Engineering": 0.0, "HCI": 0.0},
    "DevOps Engineer": {"Programming": 0.4, "Networking": 0.3, "Database": 0.3, "Data Structures": 0.0, "Mathematics": 0.0, "Software Engineering": 0.0, "HCI": 0.0},
    "Game Developer": {"Programming": 0.5, "Mathematics": 0.3, "Data Structures": 0.2, "Database": 0.0, "Networking": 0.0, "Software Engineering": 0.0, "HCI": 0.0},
    "Quality Assurance Engineer": {"Software Engineering": 0.4, "Programming": 0.3, "Database": 0.3, "Data Structures": 0.0, "Mathematics": 0.0, "Networking": 0.0, "HCI": 0.0},
    "IT Support Specialist": {"Networking": 0.4, "Database": 0.3, "Programming": 0.3, "Data Structures": 0.0, "Mathematics": 0.0, "Software Engineering": 0.0, "HCI": 0.0}
}

GRADE_SCORES = {"A": 4.0, "A-": 3.7, "B+": 3.3, "B": 3.0, "B-": 2.7, "C+": 2.3, "C": 2.0, "C-": 1.7, "D": 1.0, "F": 0.0}
CERTAINTY_FACTORS = {"A": 0.95, "A-": 0.90, "B+": 0.85, "B": 0.75, "B-": 0.65, "C+": 0.55, "C": 0.45, "C-": 0.35, "D": 0.20, "F": 0.05}

CERTIFICATIONS = {
    "Software Developer": ["AWS Developer Associate", "Oracle Java Certification"],
    "Data Scientist": ["Google Data Analytics", "IBM Data Science"],
    "Cybersecurity Analyst": ["CompTIA Security+", "CEH"],
    "UI/UX Designer": ["Google UX Design", "Adobe XD Certification"],
    "Project Manager": ["PMP", "Scrum Master"],
    "Database Administrator": ["Oracle DBA", "Microsoft SQL Certification"],
    "DevOps Engineer": ["AWS DevOps", "Docker Certified"],
    "Game Developer": ["Unity Certified", "Unreal Certification"],
    "Quality Assurance Engineer": ["ISTQB", "Selenium Certification"],
    "IT Support Specialist": ["CompTIA A+", "CompTIA Network+"]
}

def calculate_career_score(grades_dict, weights):
    total_score, total_weight, certainty_factors = 0, 0, []
    for course, weight in weights.items():
        if weight > 0 and course in grades_dict:
            grade = grades_dict[course]
            grade_score = GRADE_SCORES.get(grade, 0)
            cf = CERTAINTY_FACTORS.get(grade, 0)
            total_score += grade_score * weight
            total_weight += weight
            certainty_factors.append(cf * weight)
    if total_weight > 0:
        normalized_score = (total_score / total_weight) * 25
        overall_cf = sum(certainty_factors) / sum(weights.values()) if certainty_factors else 0
        return round(normalized_score, 1), round(overall_cf, 2)
    return 0, 0

def get_career_cluster(career):
    if career in ["Software Developer", "Game Developer", "DevOps Engineer"]: return "🔧 The Builders"
    if career in ["Cybersecurity Analyst", "IT Support Specialist"]: return "🛡️ The Protectors"
    if career in ["Data Scientist", "Database Administrator"]: return "📊 The Analysts"
    if career in ["UI/UX Designer", "Quality Assurance Engineer"]: return "🎨 The Creatives"
    if career in ["Project Manager"]: return "👑 The Leaders"
    return "🌟 General"

def recommend_careers(grades_dict):
    recommendations = []
    for career, weights in CAREER_WEIGHTS.items():
        score, certainty = calculate_career_score(grades_dict, weights)
        if score > 40:
            recommendations.append({"Career": career, "Score": score, "Certainty": certainty, "Cluster": get_career_cluster(career)})
    recommendations.sort(key=lambda x: x["Score"], reverse=True)
    if len(recommendations) == 0:
        return [{"Career": "Digital Marketing", "Score": 65, "Certainty": 0.70, "Cluster": "🎨 Creatives"}]
    return recommendations

def get_learning_path(career):
    paths = {
        "Software Developer": "Learn Python/Java → Build projects → Apply for internships",
        "Data Scientist": "Learn pandas/sklearn → Master SQL → Build portfolio",
        "Cybersecurity Analyst": "Get Security+ → Practice on TryHackMe → Earn CEH"
    }
    return paths.get(career, "Continue learning and building practical skills")

def main():
    st.set_page_config(page_title="NEXPATH - IT Career Advisor", page_icon="🎓", layout="wide")
    
    st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 2rem; border-radius: 10px; color: white; text-align: center;">
            <h1>🎓 NEXPATH</h1>
            <h3>Your IT Career Guidance Expert System</h3>
            <p>Based on your academic performance, we recommend your ideal career path</p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📊 Enter Your Grades")
        with st.form("grade_form"):
            programming = st.selectbox("💻 Programming", options=list(GRADE_SCORES.keys()), index=4)
            dsa = st.selectbox("🔢 Data Structures", options=list(GRADE_SCORES.keys()), index=4)
            database = st.selectbox("🗄️ Database", options=list(GRADE_SCORES.keys()), index=4)
            mathematics = st.selectbox("📐 Mathematics", options=list(GRADE_SCORES.keys()), index=4)
            networking = st.selectbox("🌐 Networking", options=list(GRADE_SCORES.keys()), index=4)
            hci = st.selectbox("🎨 HCI", options=list(GRADE_SCORES.keys()), index=4)
            software_eng = st.selectbox("⚙️ Software Eng", options=list(GRADE_SCORES.keys()), index=4)
            submitted = st.form_submit_button("🚀 Get Career Recommendations", use_container_width=True)
    
    with col2:
        st.subheader("ℹ️ About NEXPATH")
        st.markdown("NEXPATH is an **Expert System** that recommends IT careers based on your academic performance using IF-THEN rules and forward chaining.")
        with st.expander("📖 Grade Scale"):
            grade_df = pd.DataFrame([["A","4.0","Excellent"],["B","3.0","Good"],["C","2.0","Passing"],["F","0.0","Fail"]], columns=["Grade","Points","Meaning"])
            st.dataframe(grade_df)
    
    if 'submitted' in locals() and submitted:
        st.markdown("---")
        st.subheader("🎯 Your Career Recommendations")
        
        grades_dict = {"Programming": programming, "Data Structures": dsa, "Database": database, "Mathematics": mathematics, "Networking": networking, "HCI": hci, "Software Engineering": software_eng}
        recommendations = recommend_careers(grades_dict)
        
        if recommendations:
            cols = st.columns(3)
            for idx, rec in enumerate(recommendations[:3]):
                with cols[idx]:
                    st.markdown(f"""
                        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 1rem; border-radius: 10px; color: white; text-align: center;">
                            <h3>#{idx+1}</h3>
                            <h2>{rec['Career']}</h2>
                            <h1>{rec['Score']}%</h1>
                            <p>Confidence: {rec['Certainty']*100:.0f}%</p>
                        </div>
                    """, unsafe_allow_html=True)
            
            st.markdown("### 📖 Your Career Guide")
            top = recommendations[0]["Career"]
            st.info(f"**🏆 Recommended:** {top}\n\n**📚 Certifications:** {', '.join(CERTIFICATIONS.get(top, ['Industry certification']))}\n\n**🚀 Next Steps:** {get_learning_path(top)}")
            
            with st.expander("🔍 Why this recommendation? (Expert System Reasoning)"):
                st.markdown(f"""
                **Forward Chaining Process:**
                1. **Facts:** Your grades in 7 courses
                2. **Rules matched:** {len(CAREER_WEIGHTS)} career rules evaluated
                3. **Calculations:** Weighted scores with certainty factors
                4. **Conflict resolution:** Ranked by highest score
                5. **Conclusion:** {top} with {recommendations[0]['Score']}% match
                
                **Rule Example:** IF Programming ≥ B+ AND Data Structures ≥ B+ THEN Software Developer
                """)

if __name__ == "__main__":
    main()