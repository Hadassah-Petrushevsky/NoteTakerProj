"""Generate UI"""

import gradio as gr

from app.brief_service import generate_executive_brief

def main():

    with gr.Blocks() as demo:
        gr.Markdown(
            """
    
            # Executive Brief Generator
            Your **First Gen AI app**
            
            1. Enter a topic
            2. Paste meeting notes
            3. Click "Generate Brief"
            
        The LLM returns a structured brief
        """
        )

        topic_input = gr.Textbox(
            label="Topic",
            placeholder="e.g. Q2 Product Launch Planning",
            lines=2,
        )

        notes_input = gr.Textbox(
            label="Meeting Notes/Source Text",
            placeholder="Paste your meeting notes...",
            lines=10,
        )

        generate_button = gr.Button("Generate Brief",variant="primary")

        brief_output = gr.Markdown(label="Executive Brief")

        generate_button.click(
            generate_executive_brief,
            inputs=[topic_input, notes_input],
            outputs=brief_output,
        )

    demo.launch()

if __name__ == "__main__":
    main()