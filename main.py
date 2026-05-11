import ollama
models =["gemma3:1b"]
prompt= "What are the colors in the rainbow?"
for model in models:
    print(f"Model: {model}")
    response = ollama.chat(
        model = model,
        messages = [
            {"role":"user",
             "content":prompt}
        ]
    )
    print (response["message"]["content"])