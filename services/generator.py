from utils.logger import logger
from services.llm_service import LLMService
from prompts.resume_prompt import (
    resume_prompt,
    cover_letter_prompt,
    linkedin_prompt,
    interview_prompt,
    skills_prompt,
)
from parser.output_parser import OutputParser

class ResumeGenerator:

    def __init__(self):
        self.llm = LLMService()

    def generate_resume_summary(self, name, experience, skills, role):
        prompt = resume_prompt.format(
            name=name,
            experience=experience,
            skills=skills,
            role=role,
        )
        return self.llm.generate(prompt)

    def generate_cover_letter(self, name, experience, skills, role):
        prompt = cover_letter_prompt.format(
            name=name,
            experience=experience,
            skills=skills,
            role=role,
        )
        return self.llm.generate(prompt)

    def generate_linkedin_headline(self, skills, role):
        prompt = linkedin_prompt.format(
            skills=skills,
            role=role,
        )
        return self.llm.generate(prompt)

    def generate_interview_questions(self, skills, role):
        prompt = interview_prompt.format(
            skills=skills,
            role=role,
        )
        return self.llm.generate(prompt)

    def recommend_skills(self, skills, role):
        prompt = skills_prompt.format(
            skills=skills,
            role=role,
        )
        return self.llm.generate(prompt)


    def generate_all(self, name, experience, skills, role):

        logger.info("Generating Resume Summary...")
        resume = self.generate_resume_summary(
            name,
            experience,
            skills,
            role,
        )

        logger.info("Generating Cover Letter...")
        cover = self.generate_cover_letter(
            name,
            experience,
            skills,
            role,
        )

        logger.info("Generating LinkedIn Headline...")
        linkedin = self.generate_linkedin_headline(
            skills,
            role,
        )

        logger.info("Generating Interview Questions...")
        interview = self.generate_interview_questions(
            skills,
            role,
        )

        logger.info("Generating Recommended Skills...")
        recommended = self.recommend_skills(
            skills,
            role,
        )

        OutputParser.save("resume_summary.txt", resume)
        OutputParser.save("cover_letter.txt", cover)
        OutputParser.save("linkedin.txt", linkedin)
        OutputParser.save("interview_questions.txt", interview)
        OutputParser.save("recommended_skills.txt", recommended)

        logger.info("All documents generated successfully.")
        return {
            "resume": resume,
            "cover": cover,
            "linkedin": linkedin,
            "interview": interview,
            "recommended": recommended,
        }