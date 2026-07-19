from config import *
from pypdf import PdfReader
from pathlib import Path


def read_source_code(folder):

    source = ""

    print("\nLoading Source Files...\n")

    for file in Path(folder).rglob("*"):

        if file.is_file():

            if file.suffix.lower() in SOURCE_EXTENSIONS:

                print(file.name)

                try:

                    with open(

                        file,

                        "r",

                        encoding="utf-8",

                        errors="ignore"

                    ) as f:

                        source += f"""

==================================================
FILE : {file.name}
==================================================

{f.read()}

"""

                except:

                    pass

    return source