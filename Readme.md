# docsqanda

Spring AI demo: a chat endpoint and a RAG (Retrieval-Augmented Generation) service that answers questions about uploaded PDF documents.

## Tech Stack

- Java 21, Gradle
- Spring Boot 4.1.1
- Spring AI 2.0.1 (Ollama by default; OpenAI support present but commented out, RAG, PDF document reader)
- MariaDB vector store (cosine distance, 768 dimensions for `nomic-embed-text`)

## Prerequisites

- JDK 21
- MariaDB reachable at `localhost:3308` with a database named `springai`
- [Ollama](https://ollama.com) running locally (default model: `llama3.2`, embedding model: `nomic-embed-text`).
  An OpenAI API key is only needed if you re-enable the OpenAI model (see below).

## Configuration

Edit `src/main/resources/application.yaml`. Prefer environment variables over hard-coded secrets:

```yaml
spring:
  ai:
    model:
      chat: ollama
      embedding: ollama
    # OpenAI model commented out for now while testing with Ollama.
    # openai:
    #   api-key: ${OPENAI_API_KEY}
    ollama:
      base-url: ${OLLAMA_BASE_URL:http://localhost:11434}
      chat:
        options:
          model: ${OLLAMA_MODEL:llama3.2}
      embedding:
        options:
          model: ${OLLAMA_EMBEDDING_MODEL:nomic-embed-text}
  datasource:
    url: jdbc:mariadb://localhost:3308/springai
    username: ${DB_USERNAME}
    password: ${DB_PASSWORD}
```

> Never commit real API keys or passwords. If a key was committed, revoke and rotate it.

### Switching back to OpenAI

To use OpenAI instead:

1. In `build.gradle`, uncomment `implementation 'org.springframework.ai:spring-ai-starter-model-openai'`.
2. In `application.yaml`, uncomment the `openai:` block, set `spring.ai.model.chat`/`embedding` back to `openai`,
   and set `vectorstore.mariadb.dimensions` back to `1536` (OpenAI's `text-embedding-3-small` dimension).

## Run

Start Ollama first (either install it locally, or use the bundled Docker Compose service):

```powershell
docker compose up -d ollama db
.\gradlew.bat bootRun
```

On first run, Ollama will automatically pull the `llama3.2` and `nomic-embed-text` models if
they aren't already present locally — this can take a few minutes.

## API

| Method | Endpoint         | Description                                      |
|--------|------------------|--------------------------------------------------|
| GET    | `/chat?q=...`    | Sends a prompt directly to the LLM               |
| POST   | `/api/documents` | Uploads a PDF (multipart field `file`) and indexes it |
| GET    | `/api/ask?q=...` | Answers a question using the indexed documents   |

Examples:

```powershell
curl "http://localhost:8080/chat?q=Hello"
curl -F "file=@document.pdf" http://localhost:8080/api/documents
curl "http://localhost:8080/api/ask?q=What is this document about?"
```

Max upload size: 50MB.

## Troubleshooting

**`MariaDbDataTruncation: Incorrect vector value ... for column embedding`**

This happens when the `vector_store` table was already created with a different embedding
dimension than the one currently configured (e.g. it was created for OpenAI's 1536-dim
`text-embedding-3-small` and you've since switched to Ollama's 768-dim `nomic-embed-text`,
or vice versa). `initialize-schema: true` only creates the table if it's missing — it will
not resize an existing column. Fix it by dropping the table so it gets recreated on next
startup with the dimensions configured in `application.yaml`:

```powershell
docker exec docsqanda-db sh -c "mariadb -uroot -proot123 -e 'USE springai; DROP TABLE IF EXISTS vector_store;'"
```

Then restart the app and re-upload your documents (previously ingested chunks are lost
along with the table).

## Project Structure

```
src/main/java/com/spring/ai/first_project
├── FirstProjectApplication.java
├── controller
│   ├── ChatController.java
│   └── DocumentController.java
└── service
    ├── DocumentIngestionService.java
    └── QuestionAnswerService.java
```

## Build & Test

```powershell
.\gradlew.bat build
.\gradlew.bat test
```

