**Synthetic Data Generator using OpenAI + Gradio
**
A production-oriented Synthetic Data Generator built with Python, OpenAI, Pandas, and Gradio.

This application allows users to generate realistic, structured, and fully customizable synthetic datasets through a simple web interface. Users can define the dataset name, description, fields, and the number of records they want to generate. The application automatically creates the dataset and provides downloadable CSV and JSON files.

This project demonstrates practical AI Engineering concepts such as:

Prompt engineering
Structured data generation
JSON processing
OpenAI API integration
Real-time response streaming
Data validation
File generation
Interactive web application development
🚀 Features
Generate realistic synthetic datasets.
Create datasets dynamically using natural language.
Generate custom schemas.
Download datasets in CSV format.
Download datasets in JSON format.
Real-time streaming responses.
Input validation.
Interactive Gradio interface.
AI-powered data generation.
🏗️ Project Architecture
synthetic_data_generator
│
├── app.py
├── .env
├── synthetic_dataset.csv
├── synthetic_dataset.json
├── requirements.txt
└── README.md
⚙️ How It Works

The workflow of the application is:

User Input
        │
        ▼
Dataset Requirements
        │
        ▼
Prompt Construction
        │
        ▼
OpenAI API
        │
        ▼
JSON Response
        │
        ▼
Pandas DataFrame
        │
        ▼
CSV + JSON File Generation
        │
        ▼
Download Files
📂 File Explanation
app.py

The main application file.

Responsible for:

Loading environment variables.
Initializing the OpenAI client.
Building prompts.
Generating synthetic data.
Converting JSON into a Pandas DataFrame.
Creating downloadable files.
Building the Gradio interface.
🤖 System Prompt

The application uses a carefully designed system prompt that instructs the LLM to:

Generate only synthetic data.
Avoid real personal information.
Follow the requested schema.
Generate realistic values.
Produce unique records.
Return only valid JSON.

Example rules:

Generate ONLY synthetic data.
Return only valid JSON.
Ensure logical consistency.
Do not generate duplicate records.
📝 User Input Parameters

The application accepts four inputs:

Input	Description
Dataset Name	Name of the dataset
Description	Dataset description
Fields	Comma-separated column names
Number of Records	Number of rows to generate

Example:

Dataset Name:
Employee Dataset


Description:
Generate employee records for a software company.


Fields:
employee_id,name,department,salary,email


Number of Records:
100
🔨 Prompt Engineering

The application dynamically creates prompts.

user_message(
    dataset_name,
    description,
    fields,
    rows
)

Example generated prompt:

Generate a synthetic dataset.


Dataset Name:
Employee Dataset


Fields:
employee_id,name,department,salary,email


Number of Records:
100
🔗 OpenAI Integration

The application uses the OpenAI API.

response = open_ai.chat.completions.create(
    model="gpt-4.1-mini",
    messages=message_info(
        dataset_name,
        description,
        fields,
        rows
    ),
    stream=True
)
⚡ Streaming Responses

Instead of waiting for the complete response, the application streams data in real time.

for chunk in response:
    res += chunk.choices[0].delta.content or ""
    yield res

Benefits:

Faster user experience.
Real-time dataset generation.
Lower perceived latency.
📊 Pandas Integration

The generated JSON is converted into a Pandas DataFrame.

data = json.loads(res)


df = pd.DataFrame(data)
📁 File Generation

The application automatically generates:

CSV File
df.to_csv(
    "synthetic_dataset.csv",
    index=False
)
JSON File
df.to_json(
    "synthetic_dataset.json",
    orient="records",
    indent=4
)
⬇️ Download Support

Users can download datasets directly from the Gradio interface.

Available formats:

CSV
JSON

Download buttons become visible only after the dataset has been generated.

gr.DownloadButton()
🖥️ User Interface

The application contains two sections.

Left Panel

User inputs:

Dataset name
Description
Fields
Number of rows
Generate button
Right Panel

Generated output:

Generated dataset preview
CSV download button
JSON download button
🛡️ Input Validation

The application validates user input before generating data.

Validation rules:

Dataset name cannot be empty.
Description cannot be empty.
At least two fields are required.

Example:

if len(field_list) < 2:
    return
📦 Installation

Clone the repository:

git clone <repository_url>

Move into the project folder:

cd synthetic_data_generator

Create a virtual environment:

python -m venv .venv

Activate the environment:

.venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt
🔑 Environment Variables

Create a .env file.

OPENAI_API_KEY=your_openai_api_key
▶️ Running the Application
python app.py

The Gradio application will automatically open in your browser.

🛠️ Technologies Used
Python
OpenAI API
Gradio
Pandas
JSON
Python-dotenv
🎯 Use Cases
Machine learning experiments
Model testing
Application testing
Database population
Software demonstrations
Data science projects
AI prototyping
🚀 Future Improvements
Multiple file formats
Excel export
Database export
Dataset templates
Data visualization
Synthetic image generation
Data quality scoring
FastAPI integration
Docker deployment
💼 Why This Project Is Valuable for AI Engineer Roles

This project demonstrates several industry-relevant AI engineering skills:

LLM integration
Prompt engineering
Data generation
API development
Data processing
Gradio development
JSON handling
Interactive AI application design
