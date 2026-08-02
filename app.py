from services.generator import ResumeGenerator
from utils.validator import Validator
from utils.logger import logger

def main():

    print("\nGenerating AI Documents...\n")

    logger.info("Application Started")
    print("=" * 60)
    print("       AI Resume & Cover Letter Generator")
    print("=" * 60)

    try:

        name = input("Enter Name              : ")
        experience = input("Enter Experience        : ")
        skills = input("Enter Skills            : ")
        role = input("Enter Target Role       : ")

        Validator.validate(
            name,
            experience,
            skills,
            role
        )

        generator = ResumeGenerator()

        generator.generate_all(
            name,
            experience,
            skills,
            role
        )

        print("\n" + "=" * 60)
        logger.info("Application Finished Successfully")
        print("=" * 60)

        print("✔ Resume Summary")
        print("✔ Cover Letter")
        print("✔ LinkedIn Headline")
        print("✔ Interview Questions")
        print("✔ Recommended Skills")

        print("\nSaved in 'output' folder.")

    except Exception as e:
        logger.error(str(e))


if __name__ == "__main__":
    main()