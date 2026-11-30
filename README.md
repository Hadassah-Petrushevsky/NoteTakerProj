# AI Meeting Notes Generator Instructions

Turns messy meeting transcripts or rough notes into clean, factual summaries using a local AI model.

## Assumptions Made
- Meeting content is already available as English plain text (a transcript or rough written notes) rather than audio files.
- Meetings are standard length (~15–60 minutes) and fit within a single LLM prompt window.
- Users have Ollama installed locally with `llama3:latest` pulled.

## How to Run It

1. Make sure **Ollama** is installed and running locally with `llama3:latest` downloaded:
   ```bash
   ollama pull llama3:latest
   ```

2. Clone the repository and go into the project folder:
   ```bash
   git clone <your-github-repo-url>
   cd NoteTakerProj/Module/projectfirst
   ```

3. Install the required libraries:
   ```bash
   pip install gradio openai python-dotenv
   ```

4. Create a `.env` file inside `Module/projectfirst/` with these lines:
   ```env
   MODEL_PROVIDER=openai
   OPENAI_API_KEY=ollama
   OPENAI_MODEL=llama3:latest
   ```

5. Run the app and open the local link shown in the terminal (`http://127.0.0.1:7860`):
   ```bash
   python main.py
   ```

## Acknowledgments
- Base project architecture adapted from the [Build an AI Meeting Notes Summarizer with Python & OpenAI](https://www.youtube.com/watch?v=8I56qtRTyGs&t=2496s) tutorial, modified to run locally with Ollama (`llama3:latest`) and customized for meeting note requirements.
