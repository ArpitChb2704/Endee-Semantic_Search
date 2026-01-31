import yaml
from sentence_transformers import SentenceTransformer
from endee import Endee

# Load config
with open("config.yaml", "r") as file:
    config = yaml.safe_load(file)

# Load model
model = SentenceTransformer(config["model"]["embedding_model"])

# Connect to Endee
client = Endee()
index = client.get_index(name="semantic_texts")

query = input("Enter your search query: ")

# Encode query
q_vec = model.encode(query).tolist()

# Query index
results = index.query(
    vector=q_vec,
    top_k=config["search"]["top_k"]
)

print("\n🔍 Search Results:\n")
for r in results:
    print("-", r["meta"]["text"])
print("\n✅ Search completed!")
