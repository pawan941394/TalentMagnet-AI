
from pydantic_ai import Agent
from pydantic_ai.models.google import GoogleModel
from pydantic_ai.providers.google import GoogleProvider
from pdf_parser_Agent import extract_profile_text

# Initialize Google Gemini model
provider = GoogleProvider(api_key='Your API KEY HERE')
model = GoogleModel('gemini-3-flash-preview', provider=provider)

# Create agent with system prompt for LinkedIn profile analysis
agent = Agent(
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

def analyze_linkedin_profile():
    """Extract LinkedIn profile from PDF and analyze it"""
    try:
        # Extract profile content from PDF
        profile_content = extract_profile_text()
        
        print("=" * 60)
        print("LINKEDIN PROFILE ANALYSIS")
        print("=" * 60)
        print()
        
        # Run analysis
        result = agent.run_sync(
            f"""Please analyze the following LinkedIn profile and provide recommendations 
for improvement to attract recruiters and make it more appealing:

{profile_content}

Provide a comprehensive review with:
- Key strengths
- Areas for improvement
- Specific recommendations for each section
- Top 3 priority changes"""
        )
        
        print(result.output)
        
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Please ensure Profile.pdf exists in the root directory.")

if __name__ == "__main__":
    analyze_linkedin_profile()