def reflection_prompt(mood):

    prompts = {
        "😊 Happy": "What made you smile today?",
        "😌 Calm": "What helped you feel peaceful today?",
        "🤩 Excited": "What are you most excited about right now?",
        "😟 Stressed": "What is one thing you can let go of today?",
        "😢 Sad": "What emotions are you processing today?"
    }

    return prompts.get(mood, "Reflect on something meaningful today.")