"""Validation"""

def validate_brief_input(topic: str, source_notes: str) -> tuple[bool, str]:
    # If their is no topic ask for it
    if not topic or not topic.strip():
        return False, "Please enter a topic."

    # No notes, asks for it
    if not source_notes or not source_notes.strip():
        return False, "Please paste meeting notes or source text."

    if len(source_notes.strip()) < 20:
        return False, "Source notes are too short. Add more detail."

    return True, "Input allowed."
