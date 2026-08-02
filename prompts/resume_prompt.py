from langchain_core.prompts import PromptTemplate

# Resume Summary Prompt
resume_prompt = PromptTemplate(
    input_variables=["name", "experience", "skills", "role"],
    template="""
You are an expert resume writer.

Generate a professional ATS-friendly resume summary.

Name: {name}
Experience: {experience}
Skills: {skills}
Target Role: {role}

Keep the summary within 150 words.
"""
)

# Cover Letter Prompt
cover_letter_prompt = PromptTemplate(
    input_variables=["name", "experience", "skills", "role"],
    template="""
Write a professional cover letter.

Candidate Name:
{name}

Experience:
{experience}

Skills:
{skills}

Applying For:
{role}

Keep it formal and attractive.
"""
)

# LinkedIn Headline Prompt
linkedin_prompt = PromptTemplate(
    input_variables=["skills", "role"],
    template="""
Generate an impressive LinkedIn headline.

Skills:
{skills}

Target Role:
{role}

Maximum 20 words.
"""
)

# Interview Questions Prompt
interview_prompt = PromptTemplate(
    input_variables=["skills", "role"],
    template="""
Generate the top 10 interview questions.

Skills:
{skills}

Role:
{role}
"""
)

# Skills Recommendation Prompt
skills_prompt = PromptTemplate(
    input_variables=["skills", "role"],
    template="""
Candidate Skills:
{skills}

Target Role:
{role}

Suggest 10 additional skills to become an excellent candidate.
"""
)