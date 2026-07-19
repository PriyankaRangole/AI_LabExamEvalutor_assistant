from tkinter import Tk
from tkinter.filedialog import askopenfilename

def browse_file(

        title,

        filetypes

):

    root = Tk()

    root.withdraw()

    filename = askopenfilename(

        title=title,

        filetypes=filetypes

    )

    root.destroy()

    return filename