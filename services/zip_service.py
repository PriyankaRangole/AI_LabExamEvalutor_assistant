from config import *
from pypdf import PdfReader
from pathlib import Path
import zipfile
from utils.file_picker import *



def extract_zip(zip_path):

    folder = Path(EXTRACT_FOLDER)

    folder.mkdir(

        exist_ok=True

    )

    output = folder / Path(zip_path).stem

    output.mkdir(

        exist_ok=True

    )

    with zipfile.ZipFile(

        zip_path,

        "r"

    ) as zip_ref:

        zip_ref.extractall(output)

    print(f"\nExtracted -> {output}")

    return output


def upload_faculty_zip():

    print("\nSelect Faculty Solution ZIP")

    file = browse_file(

        "Faculty ZIP",

        [

            (

                "ZIP",

                "*.zip"

            )

        ]

    )

    if not file:

        raise Exception(

            "Faculty ZIP not selected."

        )

    return file

# ==========================================================
# Upload Student Solution
# ==========================================================

def upload_student_zip():

    print("\nSelect Student Solution ZIP")

    file = browse_file(

        "Student ZIP",

        [

            (

                "ZIP",

                "*.zip"

            )

        ]

    )

    if not file:

        raise Exception(

            "Student ZIP not selected."

        )

    return file


