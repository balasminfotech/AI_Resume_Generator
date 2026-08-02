class Validator:

    @staticmethod
    def validate(name, experience, skills, role):

        if not name.strip():
            raise ValueError("Name cannot be empty.")

        if not experience.strip():
            raise ValueError("Experience cannot be empty.")

        if not skills.strip():
            raise ValueError("Skills cannot be empty.")

        if not role.strip():
            raise ValueError("Target role cannot be empty.")

        return True