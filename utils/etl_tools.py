import os
import requests
import pandas as pd


class ETLTools:

    def __init__(self):
        pass

    def extract_load(self, url: str, destination: str, format: str):
        # we will be using api
        """
        This tool extracts the data from the API (url) and loads it into the desired destination
        Args:
            url (str): The API endpoint to extract data from.
            destination (str): The destination where the extracted data will be loaded.
        Returns:
            str: A message indicating the success or failure of the operation.
        """

        project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
        output_folder = os.path.join(project_root, destination)

        try:
            response = requests.get(url)
            response.raise_for_status()  # Raise an error for bad responses (4xx and 5xx)
            data = response.json()
            filename = os.path.join(output_folder, f"extracted_data.{format}")
            os.makedirs(output_folder, exist_ok=True)  # Create the output folder if it doesn't exist

            df = pd.json_normalize(data['results'])

            if format == "csv":
                df.to_csv(filename, index=False)
            elif format == "json":
                df.to_json(filename, orient="records", lines=True)
            elif format == "parquet":
                df.to_parquet(filename, index=False)
            else:
                return f"Unsupported Format: {format}"

            return f"Data successfully extracted and saved to {filename}"

        except requests.exceptions.RequestException as e:
            return f"Failed to extract data: {e}"
        except Exception as e:
            return f"An error occured: {e}"

    def transform_load_context(self, file_path: str):
        """
        This tool transforms the data from the specified file and loads it into the desired location
        """
        file_extension = os.path.splitext(file_path)[1].lower()

        if file_extension == ".csv":
            df = pd.read_csv(file_path)
        elif file_extension == ".parquet":
            df = pd.read_parquet(file_path)
        elif file_extension == ".json":
            df = pd.read_json(file_path, lines=True)
        else:
            return f"Unsupported file format {file_extension}"

        top_3_rows = str(df.head(3))

        return top_3_rows

    def execute_python(self, code: str):
        """
        This tool executes the provided code and returns the output
        """
        try:
            exec(code)
            return "code executed successfully"
        except Exception as e:
            return f"Failed to execute code {e}"


if __name__ == "__main__":
    obj = ETLTools()
    path = "C:\\Users\\LENOVO\\Desktop\\Agentic Ai  project\\data\\extract\\extracted_data.csv"
    print(obj.transform_load_context(path))