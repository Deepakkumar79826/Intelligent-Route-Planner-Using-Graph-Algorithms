"""
file_handler.py

File Operations
"""

from fileinput import filename
import json
import os


class FileHandler:

    @staticmethod
    def save_report(
            filename,
            content):

        try:

            with open(
                    filename,
                    "w",
                    encoding="utf-8"
            ) as file:

                file.write(content)

            print(
                f"\nReport Saved Successfully: {filename}"
            )

        except Exception as error:

            print(
                f"\nError Saving File: {error}"
            )

    @staticmethod
    def append_report(
            filename,
            content):

        try:

            with open(
                    filename,
                    "a",
                    encoding="utf-8"
            ) as file:

                file.write(content)

        except Exception as error:

            print(error)

    @staticmethod
    def read_json(
            filename):

        try:

            with open(
                    filename,
                    "r",
                    encoding="utf-8"
            ) as file:

                data = json.load(file)

            return data

        except Exception as error:

            print(
                f"Error Reading JSON: {error}"
            )

            return {}

    @staticmethod
    def file_exists(
            filename):

        return os.path.exists(
            filename
        )
    
    @staticmethod
    def load_city_graph(filename):

        try:

            with open(
                    filename,
                    "r",
                    encoding="utf-8"
            ) as file:

                return json.load(file)

        except Exception as error:

            print(
                f"Error Loading Graph: {error}"
            )

        return {}