import yaml
from sentence_transformers import SentenceTransformer
from endee import Endee, Precision

# Load config
with open("config.yaml", "r") as file:
    config = yaml.safe_load(file)

# Load embedding model
model = SentenceTransformer(config["model"]["embedding_model"])

# Connect to Endee server (must be running locally)
client = Endee()

# Create an index
client.create_index(
    name="semantic_texts",
    dimension=384,
    space_type="cosine",
    precision=Precision.INT8D
)

# Get index reference
index = client.get_index(name="semantic_texts")

# Read text data
with open("data/texts.txt", "r") as file:
    texts = file.readlines()

# Upsert vectors
vectors = []
for idx, text in enumerate(texts):
    emb = model.encode(text.strip()).tolist()
    vectors.append({
        "id": str(idx),
        "vector": emb,
        "meta": {"text": text.strip()}
    })

index.upsert(vectors)

print("✅ Stored embeddings in Endee index!")
