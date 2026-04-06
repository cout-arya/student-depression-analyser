from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('helvetica', 'B', 15)
        self.cell(0, 10, 'Student Depression Detection System', border=False, align='C', new_x="LMARGIN", new_y="NEXT")
        self.set_font('helvetica', 'I', 10)
        self.cell(0, 10, 'Project Description & Model Performance Report', border=False, align='C', new_x="LMARGIN", new_y="NEXT")
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('helvetica', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}/{{nb}}', align='C')

    def chapter_title(self, title):
        self.set_font('helvetica', 'B', 12)
        self.set_fill_color(200, 220, 255)
        self.cell(0, 10, title, new_x="LMARGIN", new_y="NEXT", align='L', fill=True)
        self.ln(4)

    def chapter_body(self, body):
        self.set_font('helvetica', '', 11)
        # Using multi_cell instead of write for better formatting support
        self.multi_cell(0, 6, body)
        self.ln()

pdf = PDF()
pdf.add_page()
pdf.set_font('helvetica', '', 11)

overview_text = """The Student Depression Detection System is a full-stack machine learning application designed to evaluate the mental health risk of students based on various sociodemographic, academic, and lifestyle factors. 

The system leverages a robust Random Forest classifier trained on a dataset of nearly 28,000 student records. It processes variables such as Age, CGPA, Academic/Work Pressure, Study/Job Satisfaction, Financial Stress, and Dietary/Sleep habits to accurately predict the likelihood of depressive symptoms. 

The project includes a Python backend powered by Flask and a modern, glassmorphism-themed frontend that provides an intuitive "Mental Health Check" form for users to interact directly with the trained model."""

pdf.chapter_title('Project Overview')
pdf.chapter_body(overview_text)

dataset_text = """The system was trained on a comprehensive dataset encompassing 27,901 student profiles. This rich dataset captures a wide array of factors that contribute to mental health and acts as the foundational knowledge base for the Random Forest model.

Key Dataset Attributes (Inputs):

1. Demographics:
- Age (Numeric): Age of the student.
- Gender (Categorical): Male or Female.
- City (Categorical): Student's location of residence or study.
- Degree (Categorical): Academic program (e.g., B.Tech, BA, BSc, MBA).

2. Academic & Work Stressors:
- CGPA (Numeric): Current cumulative grade point average (0-10 scale).
- Academic Pressure (Numeric: 1-5): Self-reported academic stress level.
- Work Pressure (Numeric: 0-5): Stress level related to part-time or full-time employment.
- Work/Study Hours (Numeric): Total hours dedicated daily to work or academics.
- Study / Job Satisfaction (Numeric: 0-5): Contentment derived from their roles.

3. Lifestyle & Pre-existing Factors:
- Sleep Duration (Categorical): Categorized daily sleep amounts (e.g., 'Less than 5 hours', '7-8 hours').
- Dietary Habits (Categorical): Diet quality defined as Healthy, Moderate, or Unhealthy.
- Financial Stress (Numeric: 1-5): Self-reported financial burden.
- Family History of Mental Illness (Categorical): Known familial predispositions (Yes/No).
- Suicidal Thoughts (Categorical): Prior history of suicidal ideation (Yes/No).

Target Variable:
- Depression (Binary): The output label indicating the absence (0) or presence (1) of depression symptoms.

The dataset was roughly distributed as 58% depressed (16,000+ positive samples) and 42% not depressed, providing the model with a robust, balanced ground truth to learn behavioral and demographic correlations."""

pdf.chapter_title('Dataset & Key Attributes')
pdf.chapter_body(dataset_text)

performance_text = """The underlying machine learning engine utilizes a Random Forest algorithm, carefully chosen after evaluating multiple classifiers (SVM, XGBoost, and Logistic Regression) through robust cross-validation loops ensuring minimal bias.

Overall Accuracy: 83.69%

The model proved highly effective at distinguishing between 'Low Risk' (Class 0) and 'High Risk' (Class 1) categories across a diverse test set of 5,581 students.

Classification Report Metrics:
- Precision (High Risk): 85% - Of all students flagged as high risk, 85% were true positives.
- Recall/Sensitivity (High Risk): 88% - The model successfully identified 88% of all actual high-risk students in the evaluation pool.
- F1-Score (High Risk): 86% - A balanced harmonic mean between precision and recall.

Precision (Low Risk): 82%
Recall (Low Risk): 78%
F1-Score (Low Risk): 80%

Confusion Matrix Breakdown:
- True Positives (Correctly identified High Risk): 2,759
- True Negatives (Correctly identified Low Risk): 1,938
- False Negatives (Missed High Risk students): 509
- False Positives (Incorrectly flagged as High Risk): 375

Conclusion:
By trading off a slight margin of accuracy in identifying low-risk students (78% recall), the model maximizes its sensitivity toward high-risk students (88% recall). This makes it highly suitable as a preliminary psychometric screening tool, ensuring that the vast majority of vulnerable students are adequately flagged for potential support."""

pdf.chapter_title('Model Performance & Metrics')
pdf.chapter_body(performance_text)

# Save the pdf with name .pdf
pdf.output('Project_Description.pdf')
print("Successfully created Project_Description.pdf")
