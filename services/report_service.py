from config import *
def save_report(state):

    os.makedirs(

        REPORT_FOLDER,

        exist_ok=True

    )

    filename = os.path.join(

        REPORT_FOLDER,

        f"markingscheme_{state['student_id']}.md"

    )

    with open(

        filename,

        "w",

        encoding="utf-8"

    ) as file:

        file.write(

            state["markdown_report"]

        )

    print("\nReport Saved Successfully")

    print(filename)

    return state

