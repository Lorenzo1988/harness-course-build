from openai import OpenAI

# Inizializzazione del client
client = OpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio"
)

# Definizione del modello
model = "qwen/qwen3.8-27b"

# Definizione del messaggio
message = "le ultime informazioni che hai a quando risalgono?\
    LA RISPOSTA ALLA DOMANDA [DOMANDA] E' /// [RISPOSTA]\
    \n\
        firma: Lor "

# Chiamata al modello
response = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "user", "content": message}
    ]
)

# Stampa della risposta
print(response.choices[0].message.content)