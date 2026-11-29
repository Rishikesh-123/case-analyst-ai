# Case Analyst AI

Upload an MBA case study as a PDF and get back a structured analysis: the core problem, key stakeholders, financial highlights, strategic options and a recommendation. Built with the Claude API and a Streamlit interface.

## How it works
1. The app extracts the text from the uploaded PDF with PyPDF2.
2. It sends that text to Claude with a fixed analyst prompt asking for five sections.
3. The response is shown on the page as formatted Markdown.

## Run it
```bash
git clone https://github.com/Rishikesh-123/case-analyst-ai
cd case-analyst-ai
python3 -m venv venv && source venv/bin/activate
pip install streamlit anthropic python-dotenv PyPDF2
echo "ANTHROPIC_API_KEY=your_key_here" > .env
streamlit run app.py
```
The `.env` file is ignored by git, so your key stays on your machine.

## Limitations
- Text only. Scanned PDFs without a text layer, tables and charts are not read.
- The whole case is sent in one request, so very long cases can exceed the model's input limit.
- The output is a first-pass analysis to react to, not a finished answer. Check any number against the case.
- No automated tests yet.

## Built with
Python, Streamlit, Anthropic Claude API, PyPDF2, python-dotenv.
