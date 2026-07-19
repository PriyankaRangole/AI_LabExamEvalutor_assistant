flowchart TD

    A([Start])

    A --> B[Load .env Configuration]
    B --> C[Load config/markingschema.json]

    C --> D[Upload Question Paper]
    D --> E[Upload Faculty Solution ZIP]
    E --> F[Upload Student Solution ZIP]
    F --> G[Enter Student ID]

    G --> H[Extract Faculty ZIP]
    G --> I[Extract Student ZIP]

    H --> J[Load Faculty Source Code]
    I --> K[Load Student Source Code]

    D --> L

    J --> L
    K --> L
    C --> L

    subgraph LANGGRAPH_WORKFLOW ["LangGraph Workflow"]

        L[Initialize Evaluation State]

        L --> QA

        subgraph AGENTS ["AI Agents"]

            QA[Question Analyzer Agent]

            CA[Code Analyzer Agent]

            PB[Prompt Builder Agent]

            EA[Evaluation Agent]

            MC[Marks Calculator Agent]

            RG[Report Generator Agent]

        end

        QA --> CA

        CA --> PB

        PB --> EA

        EA --> MC

        MC --> RG

    end

    QA --> M1[Extract Required Classes]

    QA --> M2[Extract Required Functionalities]

    QA --> M3[Extract Required Validations]

    QA --> M4[Read Generic Marking Schema]

    PB --> P1[Build Evaluation Prompt]

    EA --> G1[(Groq Llama 3.3)]

    G1 --> EVAL[Evaluation JSON]

    EVAL --> MC

    MC --> MARKS[Calculate Partial / Full Marks]

    MARKS --> RG

    RG --> JSON[Console JSON Output]

    RG --> MD[Generate Markdown Report]

    MD --> SAVE[reports/markingscheme_studentid.md]

    SAVE --> END([End])