graph LR

User((Faculty))

User --> QuestionPaper
User --> FacultyZIP
User --> StudentZIP

QuestionPaper --> QuestionAgent

FacultyZIP --> Extraction

StudentZIP --> Extraction

Extraction --> SourceLoader

SourceLoader --> CodeAgent

QuestionAgent --> PromptBuilder

CodeAgent --> PromptBuilder

PromptBuilder --> Groq

Groq --> EvaluationAgent

EvaluationAgent --> MarksCalculator

MarksCalculator --> MarkdownGenerator

MarkdownGenerator --> Report

Report[(markingscheme_studentid.md)]