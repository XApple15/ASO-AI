import os

def get_file_content(file_path: str) -> str:
    """
    Tool Name: Get File Content

    Description:
        Reads the content of a file specified by the `file_path` parameter and returns it as a string.

    Parameters:
        file_path (str): The absolute or relative path to the file whose content needs to be read.

    Returns:
        str: The content of the file as a string.

    Raises:
        FileNotFoundError: If the file does not exist or cannot be read.
        Exception: For any other errors encountered during file reading.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except Exception as e:
        raise FileNotFoundError(f"Error reading file '{file_path}': {e}")

def list_directory(dir_path: str) -> list[str]:
    """
    Tool Name: List Directory

    Description:
        Lists all files and directories in the specified directory path.

    Parameters:
        dir_path (str): The absolute or relative path to the directory to be listed.

    Returns:
        list[str]: A list of file and directory names in the specified directory.

    Raises:
        FileNotFoundError: If the directory does not exist or cannot be accessed.
        Exception: For any other errors encountered during directory listing.
    """
    try:
        return os.listdir(dir_path)
    except Exception as e:
        raise FileNotFoundError(f"Error listing directory '{dir_path}': {e}")