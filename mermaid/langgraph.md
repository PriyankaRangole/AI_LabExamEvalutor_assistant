flowchart LR

START([Start])

START --> QA

QA[Question Analyzer Agent]

QA --> CA

CA[Code Analyzer Agent]

CA --> PB

PB[Prompt Builder Agent]

PB --> EA

EA[Evaluation Agent]

EA --> MC

MC[Marks Calculator]

MC --> RG

RG[Report Generator]

RG --> END([End])