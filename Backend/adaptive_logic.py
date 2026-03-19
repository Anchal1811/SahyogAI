def get_curriculum_plan(disability, predicted_score):
    """
    Returns a personalized learning path based on student needs.
    """
    plan = {
        "Status": "Normal",
        "Strategy": "Standard Multimodal Learning",
        "Tools": "Interactive Quizzes, Video Lectures"
    }

    # Logic based on Score (Remedial Needs)
    if predicted_score < 70:
        plan["Status"] = "Needs Reinforcement"
        plan["Strategy"] = "Revision-Heavy Path (Focus on Fundamentals)"

    # Logic based on Disability (Adaptive Needs)
    if disability == "ADHD":
        plan["Strategy"] = "Micro-learning (15-min modules) with high engagement."
        plan["Tools"] = "Pomodoro Timer, Gamified Flashcards"
    elif disability == "Dyslexia":
        plan["Strategy"] = "Audio-Visual heavy content (Minimized Reading)."
        plan["Tools"] = "OpenDyslexic Font, Text-to-Speech (TTS)"
    elif disability == "Visual Impairment":
        plan["Strategy"] = "Screen-reader optimized text and Braille summaries."
        plan["Tools"] = "Voice Navigation, High-Contrast UI"

    return plan