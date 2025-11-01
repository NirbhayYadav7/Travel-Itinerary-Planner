from flask import Flask, render_template, request, send_from_directory
from utils.ai_engine import generate_itinerary
from utils.pdf_generator import create_pdf
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    user_prompt = request.form['prompt']
    itinerary_text = generate_itinerary(user_prompt)
    
    pdf_path = create_pdf(itinerary_text)
    pdf_name = os.path.basename(pdf_path)
    
    return render_template('result.html', itinerary=itinerary_text, pdf_name=pdf_name)

@app.route('/download/<pdf_name>')
def download(pdf_name):
    return send_from_directory('generated_files', pdf_name, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
