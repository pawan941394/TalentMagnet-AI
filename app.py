import streamlit as st
from pydantic_ai import Agent
from pydantic_ai.models.google import GoogleModel
from pydantic_ai.providers.google import GoogleProvider
from agents.pdf_parser_Agent import extract_profile_text
import os

# Set page config
st.set_page_config(
    page_title="LinkedIn Profile & Post Creator",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-title {
        text-align: center;
        color: #0A66C2;
        margin-bottom: 30px;
    }
    .section-header {
        color: #0A66C2;
        border-bottom: 3px solid #0A66C2;
        padding-bottom: 10px;
        margin-top: 20px;
        margin-bottom: 15px;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        padding: 15px;
        border-radius: 5px;
        color: #155724;
    }
    .info-box {
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        padding: 15px;
        border-radius: 5px;
        color: #0c5460;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize Google Gemini model
@st.cache_resource
def get_model():
    api_key = os.getenv('GOOGLE_API_KEY')
    if not api_key:
        st.error('❌ Google API key not found. Please add GOOGLE_API_KEY to your .env file.')
        st.stop()
    provider = GoogleProvider(api_key=api_key)
    model = GoogleModel('gemini-3-flash-preview', provider=provider)
    return model

@st.cache_resource
def get_review_agent():
    model = get_model()
    return Agent(
        model,
        system_prompt="""You are an expert LinkedIn profile reviewer and career coach. 
Your task is to analyze a LinkedIn profile and provide detailed, actionable recommendations.

When reviewing a profile, you should:
1. **Identify Strengths** - Highlight what's working well in the profile
2. **Spot Weaknesses** - Point out areas that need improvement
3. **Recruiter Appeal** - Suggest changes that will make the profile attractive to recruiters
4. **Specific Recommendations** - Provide concrete improvements for each section
5. **Priority Actions** - List top 3 things to fix immediately

Be specific, professional, and constructive in your feedback."""
    )

@st.cache_resource
def get_post_agent():
    model = get_model()
    return Agent(
        model,
        system_prompt="""You are an expert LinkedIn content creator and personal branding specialist.
Your task is to create engaging, professional LinkedIn posts that showcase skills and experience.

When creating posts, you should:
1. **Showcase Expertise** - Highlight technical skills, achievements, and experience
2. **Tell a Story** - Make posts relatable and engaging for recruiters
3. **Use Best Practices** - Include relevant hashtags, call-to-action, and engaging tone
4. **Recruiter Appeal** - Focus on what hiring managers want to see
5. **Professional Yet Personal** - Balance professionalism with authenticity
6. **Different Angles** - Each post should have a unique angle (achievement, insight, lesson learned, etc.)

Create posts that are:
- 200-300 words each
- Formatted nicely with line breaks and emojis where appropriate
- Optimized for LinkedIn algorithm
- Likely to generate engagement and recruiter interest"""
    )

# Main title
st.markdown("<h1 class='main-title'>💼 LinkedIn Profile & Post Creator</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #666;'>Analyze your profile and create engaging LinkedIn posts to attract recruiters</p>", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### ⚙️ Settings")
    st.info("Make sure Profile.pdf exists in the root directory before proceeding.")
    
    if os.path.exists("./Profile.pdf"):
        st.markdown("<div class='success-box'>✅ Profile.pdf found!</div>", unsafe_allow_html=True)
    else:
        st.markdown("<div class='info-box'>⚠️ Profile.pdf not found. Please add it to the root directory.</div>", unsafe_allow_html=True)

# Create tabs
tab1, tab2, tab3 = st.tabs(["📊 Profile Analysis", "✍️ Create Posts", "📋 Full Workflow"])

# Tab 1: Profile Analysis
with tab1:
    st.markdown("<h2 class='section-header'>LinkedIn Profile Analysis</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("### What This Does:")
        st.markdown("""
        - Extracts text from your Profile.pdf
        - Analyzes your skills, experience, and strengths
        - Identifies areas for improvement
        - Provides recruiter-focused recommendations
        """)
    
    with col2:
        st.markdown("### Expected Output:")
        st.markdown("""
        - Key strengths in your profile
        - Areas that need improvement
        - Specific recommendations
        - Top 3 priority changes
        """)
    
    if st.button("🔍 Analyze My Profile", key="analyze_btn", use_container_width=True):
        try:
            with st.spinner("Extracting profile and analyzing..."):
                # Extract profile
                profile_content = extract_profile_text()
                
                # Get analysis
                review_agent = get_review_agent()
                result = review_agent.run_sync(
                    f"""Please analyze the following LinkedIn profile and provide recommendations 
for improvement to attract recruiters and make it more appealing:

{profile_content}

Provide a comprehensive review with:
- Key strengths
- Areas for improvement
- Specific recommendations for each section
- Top 3 priority changes"""
                )
                
                st.markdown("<div class='success-box'>✅ Analysis Complete!</div>", unsafe_allow_html=True)
                st.markdown(result.output)
                
        except FileNotFoundError:
            st.error("❌ Profile.pdf not found. Please add it to the root directory.")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

# Tab 2: Create Posts
with tab2:
    st.markdown("<h2 class='section-header'>Generate LinkedIn Posts</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("### Post Features:")
        st.markdown("""
        - 3 unique posts with different angles
        - 200-300 words each
        - Recruiter-optimized content
        - Includes hashtags and emojis
        - Call-to-action included
        """)
    
    with col2:
        st.markdown("### Post Types:")
        st.markdown("""
        1. **Achievement** - Recent success/project
        2. **Insight** - Industry wisdom/lesson learned
        3. **Growth** - Personal development journey
        """)
    
    if st.button("✨ Generate Posts", key="generate_btn", use_container_width=True):
        try:
            with st.spinner("Analyzing profile and generating posts..."):
                # Extract profile
                profile_content = extract_profile_text()
                
                # Generate posts
                post_agent = get_post_agent()
                result = post_agent.run_sync(
                    f"""Based on the following LinkedIn profile, create 3 unique, engaging posts 
that will attract recruiters and showcase the person's skills and experience:

{profile_content}

Requirements:
1. Create exactly 3 posts
2. Each post should be 200-300 words
3. Each post should have a different angle/theme:
   - Post 1: A recent achievement or project success
   - Post 2: An industry insight or lesson learned
   - Post 3: Personal growth or skill development journey
4. Include relevant hashtags (3-5 per post)
5. Include appropriate emojis
6. Add a call-to-action at the end
7. Format each post clearly with "POST 1:", "POST 2:", "POST 3:" headers

Make sure the posts are professional, authentic, and likely to be noticed by recruiters."""
                )
                
                st.markdown("<div class='success-box'>✅ Posts Generated Successfully!</div>", unsafe_allow_html=True)
                st.markdown(result.output)
                
                # Add copy to clipboard feature
                st.markdown("### 📋 Copy Posts")
                if st.button("Copy All Posts to Clipboard"):
                    st.info("Posts have been displayed above. You can manually copy them or use your browser's copy feature.")
                
        except FileNotFoundError:
            st.error("❌ Profile.pdf not found. Please add it to the root directory.")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

# Tab 3: Full Workflow
with tab3:
    st.markdown("<h2 class='section-header'>Complete LinkedIn Optimization Workflow</h2>", unsafe_allow_html=True)
    
    st.markdown("""
    ### Step-by-Step Process:
    
    **Step 1:** Analyze your current LinkedIn profile to identify strengths and weaknesses
    
    **Step 2:** Based on the analysis, generate 3 unique, recruiter-attracting posts
    
    **Step 3:** Share the posts on LinkedIn to increase visibility
    
    ---
    """)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("Step 1: Analyze Profile", use_container_width=True):
            st.session_state.step = 1
    
    with col2:
        if st.button("Step 2: Create Posts", use_container_width=True):
            st.session_state.step = 2
    
    with col3:
        if st.button("Step 3: View & Share", use_container_width=True):
            st.session_state.step = 3
    
    st.markdown("---")
    
    if "step" in st.session_state:
        if st.session_state.step == 1:
            st.subheader("📊 Step 1: Profile Analysis")
            
            if st.button("🔍 Analyze My Profile Now", key="full_analyze", use_container_width=True):
                try:
                    with st.spinner("Analyzing your profile..."):
                        profile_content = extract_profile_text()
                        review_agent = get_review_agent()
                        result = review_agent.run_sync(
                            f"""Please analyze the following LinkedIn profile and provide recommendations 
for improvement to attract recruiters and make it more appealing:

{profile_content}

Provide a comprehensive review with:
- Key strengths
- Areas for improvement
- Specific recommendations for each section
- Top 3 priority changes"""
                        )
                        
                        st.markdown("<div class='success-box'>✅ Analysis Complete!</div>", unsafe_allow_html=True)
                        st.markdown(result.output)
                        st.session_state.step = 2
                        st.success("Ready to proceed to Step 2? Click 'Step 2: Create Posts' above!")
                except Exception as e:
                    st.error(f"Error: {str(e)}")
        
        elif st.session_state.step == 2:
            st.subheader("✍️ Step 2: Generate Posts")
            
            if st.button("✨ Generate Posts Now", key="full_generate", use_container_width=True):
                try:
                    with st.spinner("Generating posts..."):
                        profile_content = extract_profile_text()
                        post_agent = get_post_agent()
                        result = post_agent.run_sync(
                            f"""Based on the following LinkedIn profile, create 3 unique, engaging posts 
that will attract recruiters and showcase the person's skills and experience:

{profile_content}

Requirements:
1. Create exactly 3 posts
2. Each post should be 200-300 words
3. Each post should have a different angle/theme:
   - Post 1: A recent achievement or project success
   - Post 2: An industry insight or lesson learned
   - Post 3: Personal growth or skill development journey
4. Include relevant hashtags (3-5 per post)
5. Include appropriate emojis
6. Add a call-to-action at the end
7. Format each post clearly with "POST 1:", "POST 2:", "POST 3:" headers

Make sure the posts are professional, authentic, and likely to be noticed by recruiters."""
                        )
                        
                        st.markdown("<div class='success-box'>✅ Posts Generated!</div>", unsafe_allow_html=True)
                        st.markdown(result.output)
                        st.session_state.step = 3
                        st.success("Ready for Step 3? Click 'Step 3: View & Share' above!")
                except Exception as e:
                    st.error(f"Error: {str(e)}")
        
        elif st.session_state.step == 3:
            st.subheader("📋 Step 3: View & Share")
            st.markdown("""
            Your posts are now ready to share! 
            
            ### Next Actions:
            1. **Copy** each post from above
            2. **Open LinkedIn** in a new tab
            3. **Paste** the post in the compose box
            4. **Add media** if desired (images, videos)
            5. **Schedule or Post** immediately
            
            ### Tips for Maximum Engagement:
            - Post during peak hours (9-10 AM or 5-6 PM)
            - Engage with comments promptly
            - Use all hashtags provided
            - Consider spacing posts 2-3 days apart
            """)
            
            if st.button("🔄 Start Over", use_container_width=True):
                st.session_state.step = 1
                st.rerun()

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; font-size: 12px;'>
    <p>Made with ❤️ for LinkedIn Success | Powered by Google Gemini AI</p>
    <p>Keep your Profile.pdf updated for better recommendations!</p>
</div>
""", unsafe_allow_html=True)
