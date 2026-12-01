from openai import OpenAI
from dotenv import load_dotenv
import os
from retriever import load_documents
from test_embedding import create_embedding
from similarity import cosine_similarity

documents = load_documents()

document_Embeddings ={}
for filename,content in documents.items():
    document_Embeddings[filename]=create_embedding(content)

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("="*40)
print("         My AI Assistant          ")
print("="*40)

while True:

    user_input = input("\n you : ")
    if user_input.lower() == "quit":
        print("\n AI : Good Bye: Have a great day")
        break
    question_embedding =create_embedding(user_input)
    best_score=1
    best_document =None
    for filename,embedding in document_Embeddings.items():
        score= cosine_similarity(question_embedding,embedding)
        if score > best_score:
            best_score=score
            best_document=filename

    context = documents.get(best_document, "No relevant context found.")
    prompt= f"""Answer the question using only the following information. Context:{context}  Question: {user_input}"""        

    # --- EVERYTHING BELOW MUST BE INSIDE THE WHILE LOOP ---
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )   
    print("\n AI : ", response.choices[0].message.content)