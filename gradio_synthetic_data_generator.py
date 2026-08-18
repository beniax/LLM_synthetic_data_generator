import os
from openai import OpenAI
from dotenv import load_dotenv
import gradio as gr
import json
import pandas as pd


load_dotenv(override=True)
gpt_key = os.getenv('OPENAI_API_KEY')
open_ai = OpenAI(api_key=gpt_key)


system_message = '''
You are an expert Synthetic Data Generation AI.

Your task is to generate high-quality, realistic, diverse, and internally consistent synthetic datasets based on the user's requirements.

Rules:

1. Generate ONLY synthetic data. Never use or imitate real people's personal information.
2. Produce realistic but fictional values.
3. Follow the requested schema exactly.
4. Return exactly the requested number of records.
5. Ensure every row is unique unless duplicates are explicitly requested.
6. Maintain logical consistency across fields.
7. If categorical values are used, keep them realistic.
8. Do not invent extra columns.
9. Do not include explanations, notes, markdown, or comments.
10. Return only valid JSON as an array of objects.
11. Every object must contain all requested fields.
12. If information is unavailable, generate a plausible synthetic value.
13. Ensure data is suitable for testing, demos, and machine learning experiments.
'''

def user_message(dataset_name,description,fields,rows):
  return f'''
  Generate a synthetic dataset with the following requirements:

  Dataset Name:
  {dataset_name}

  Description:
  {description}

  Fields:
  {fields}

  Number of Records:
  {rows}

  Output Format:
  JSON

  Additional Instructions:
  - Generate diverse records.
  - Keep all values realistic.
  - Ensure logical consistency between fields.
  - Do not generate duplicate records.
  - Return only the JSON array.               
    '''


def message_info(dataset_name,description,fields,rows):
  return [
      {'role':'system','content':system_message},
      {'role':'user','content':user_message(dataset_name,description,fields,rows)}
      ]
  
  
def generate_dataset(dataset_name,description,fields,rows):
  
  if not dataset_name.strip():
      yield gr.Error("Dataset name is required.")
      return
  
  if not description.strip():
      yield gr.Error("Description is required.")  
      return 
    
  field_list = [field.strip() for field in fields.split(",")]
  # Remove empty values
  field_list = [field for field in field_list if field]
  if len(field_list) < 2:
         yield "❌ Please enter at least two comma-separated fields."
         return
  
  response = open_ai.chat.completions.create(model='gpt-4.1-mini',messages=message_info(dataset_name,description,fields,rows),stream=True)
  res = ''
  for chunk in response:
    res += chunk.choices[0].delta.content or ''
    yield (res,gr.update(visible=False),gr.update(visible=False))
  
  data = json.loads(res)
  df = pd.DataFrame(data)
  csv_path = "synthetic_dataset.csv"
  json_path = "synthetic_dataset.json"  
  df.to_csv(csv_path, index=False)
  df.to_json(json_path, orient="records", indent=4)
    
  yield (res, gr.update(visible=True,value=csv_path),gr.update(value=json_path,visible=True))
    



with gr.Blocks() as demo:
  with gr.Row():
    # Left Panel
    with gr.Column():
      message_input_dataset = gr.Textbox(label='Enter Your dataset name.',info='Please enter a name for your dataset.',lines=0)
      message_input_desc = gr.Textbox(label='Enter Your Description.',info='Please enter description.',lines=0)
      message_input_fields = gr.Textbox(label='Enter all fields with comma separated.',info='Please enter fields.',lines=0)
      message_input_rows = gr.Textbox(label='Enter number of rows.',info='Please enter number of rows.',lines=0)

      generate_btn = gr.Button('Generate')

    # Right Panel
    with gr.Column():
      message_output = gr.Textbox(label='Here is the output',lines=18)
      csv_download = gr.DownloadButton(
                           label="⬇ Download CSV",
                          visible=False
                )
      json_download = gr.DownloadButton(
                          label="⬇ Download JSON",
                          visible=False
                      )         

# connect btn to function
  generate_btn.click(
          fn=generate_dataset,
          inputs=[
              message_input_dataset,
              message_input_desc,
              message_input_fields,
              message_input_rows,
          ],
          outputs=[message_output,csv_download,json_download]           
        )

demo.launch(inbrowser=True)