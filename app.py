import requests  # [cite: 40]

url = "http://localhost:11434/api/generate"  # [cite: 41]

# Prompt the user for input in the console
prompt = input("Enter your question: ")  # [cite: 42]

payload = {
    "model": "qwen3:4b",  # [cite: 43, 44]
    "prompt": prompt,     # [cite: 45]
    "stream": False       # [cite: 46]
}  # [cite: 47]

# Send the request to your local Ollama server
response = requests.post(url, json=payload)  # [cite: 48]
result = response.json()  # [cite: 49]

print("\nModel Response:\n")  # [cite: 50]
print(result["response"])  # [cite: 51]S