# Mini Meilisearch Example

This is a simple example of how to use Meilisearch for indexing and searching documents.

Seach with both keyword and semantic search capabilities, powered with `sentence-transformers` without the need of third-party API integrations.

## Quick Start

Setup environment:

```bash
pip install -r requirements.txt

# Start Meilisearch server
docker run -it --rm -p 7700:7700 -v $(pwd)/meili_data:/meili_data getmeili/meilisearch
```

Run the indexer to index documents:

```bash
python index.py
```

Run the server and start to search:

```bash
python serve.py

# Go to http://localhost:8000 to use the search interface
```

## Document format

The document to be indexed should be in JSON format and at least contain the following fields:

```json
{
    "id": "unique_document_id",
    "title": "Document Title",
    "content": "The main content of the document goes here."
},
```

Additional fields can be added as needed.

## Semantic Ratio

By default, the search combines both keyword and semantic search results with ratios 7:3. You can adjust the ratio in `index.py:44`, changing the number for `semanticRatio` between 0 and 1.
