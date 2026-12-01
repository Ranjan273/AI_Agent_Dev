from openai import OpenAI
from similarity import cosine_similarity


"""text1="Python is a programming language"
text2="Python used for software developement"
text3="pizza is delicious" """

client = OpenAI(base_url="http://localhost:11434/v1",api_key="ollama")


"""embedding1 = client.embeddings.create(model="nomic-embed-text",input=text1).data[0].embedding
embedding2 = client.embeddings.create(model="nomic-embed-text",input=text2).data[0].embedding
embedding3 = client.embeddings.create(model="nomic-embed-text",input=text3).data[0].embedding

##embedding = response.data[0].embedding
##print(type(embedding))
print(len(embedding1))
print(len(embedding2))
print(len(embedding3))

score=cosine_similarity(embedding1,embedding2)
score1=cosine_similarity(embedding1,embedding3)
print(score)
print(score1)"""

def create_embedding(content):
    embedding1=client.embeddings.create(model="nomic-embed-text",input=content).data[0].embedding
    return embedding1