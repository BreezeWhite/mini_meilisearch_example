from sentence_transformers import SentenceTransformer
import meilisearch
import json
import glob

client = meilisearch.Client("http://localhost:7700")

# Available models: https://sbert.net/docs/sentence_transformer/pretrained_models.html#original-models
model = SentenceTransformer("distiluse-base-multilingual-cased-v1")

db_index = client.index("articles")


def index_meilisearch():
    db_index.update_settings(
        {
            "embedders": {
                "default": {
                    "source": "userProvided",
                    "dimensions": model.get_sentence_embedding_dimension(),
                }
            }
        }
    )

    files = glob.glob("./articles_json/*.json")
    docs = []
    for idx, file in enumerate(files):
        print(f"{idx + 1} / {len(files)} - {file}")
        doc = json.load(open(file))
        doc["_vectors"] = {"default": model.encode(doc["content"]).tolist()}
        docs.append(doc)

        if len(docs) >= 10:
            print("Adding documents")
            db_index.add_documents(docs)
            docs = []


def search_meilisearch(q: str):
    return db_index.search(
        q,
        {
            "hybrid": {"semanticRatio": 0.3, "embedder": "default"},
            "vector": model.encode(q).tolist(),
        },
    )
