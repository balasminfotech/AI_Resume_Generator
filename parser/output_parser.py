import os

from config.config import OUTPUT_FOLDER


class OutputParser:

    @staticmethod
    def save(filename, content):
        """
        Save generated content to a text file.
        """

        os.makedirs(OUTPUT_FOLDER, exist_ok=True)

        filepath = os.path.join(OUTPUT_FOLDER, filename)

        with open(filepath, "w", encoding="utf-8") as file:
            file.write(content)

        return filepath