
from pydantic_ai import Agent
from pydantic_ai.models.google import GoogleModel
from pydantic_ai.providers.google import GoogleProvider
from pdf_parser_Agent import extract_profile_text

# Initialize Google Gemini model
provider = GoogleProvider(api_key='Your API KEY HERE')
model = GoogleModel('gemini-3-flash-preview', provider=provider)

# Create agent for LinkedIn post creation
post_agent = Agent(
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

def generate_linkedin_posts():
    """Extract profile and generate LinkedIn posts to attract recruiters"""
    try:
        # Extract profile content from PDF
        profile_content = extract_profile_text()
        
        print("=" * 70)
        print("LINKEDIN POST CREATOR - RECRUITER ATTRACTION POSTS")
        print("=" * 70)
        print()
        
        # Generate posts based on profile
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
        
        print(result.output)
        print()
        print("=" * 70)
        print("Posts generated successfully! Ready to share on LinkedIn.")
        print("=" * 70)
        
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Please ensure Profile.pdf exists in the root directory.")

if __name__ == "__main__":
    generate_linkedin_posts()