# docsqanda

Spring AI demo: a chat endpoint and a RAG (Retrieval-Augmented Generation) service that answers questions about uploaded PDF documents.

## Tech Stack

- Java 21, Gradle
- Spring Boot 4.1.1
- Spring AI 2.0.1 (OpenAI, RAG, PDF document reader)
- MariaDB vector store (cosine distance, 1536 dimensions)

## Prerequisites

- JDK 21
- MariaDB reachable at `localhost:3308` with a database named `springai`
- An OpenAI API key

## Configuration

Edit `src/main/resources/application.yaml`. Prefer environment variables over hard-coded secrets:

```yaml
spring:
  ai:
    openai:
      api-key: ${OPENAI_API_KEY}
  datasource:
    url: jdbc:mariadb://localhost:3308/springai
    username: ${DB_USERNAME}
    password: ${DB_PASSWORD}
```

> Never commit real API keys or passwords. If a key was committed, revoke and rotate it.

## Run

```powershell
$env:OPENAI_API_KEY="your-key"
.\gradlew.bat bootRun
```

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

