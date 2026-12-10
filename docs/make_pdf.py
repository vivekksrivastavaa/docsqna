from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, Preformatted, PageBreak)

ss = getSampleStyleSheet()
body = ss["BodyText"]
h1, h2 = ss["Heading1"], ss["Heading2"]
code = ParagraphStyle("code", fontName="Courier", fontSize=8, leading=10,
                      backColor=colors.whitesmoke, borderPadding=4)


def P(t): return Paragraph(t, body)
def C(t): return Preformatted(t, code)
def S(): return Spacer(1, 8)


def table(rows, widths):
    t = Table([[Paragraph(str(c), body) for c in r] for r in rows], colWidths=widths)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    return t


s = []
s += [Paragraph("docsqanda - Project Documentation", ss["Title"]),
      P("A Spring AI application that provides a plain chat endpoint and a "
        "Retrieval-Augmented Generation (RAG) service for answering questions "
        "about uploaded PDF documents."), S()]

s += [Paragraph("1. Technology Stack", h1),
      table([["Component", "Details"],
             ["Language / Build", "Java 21, Gradle"],
             ["Framework", "Spring Boot 4.1.1 (WebMVC, JDBC)"],
             ["AI", "Spring AI 2.0.1 (OpenAI chat + embeddings, RAG, PDF reader)"],
             ["Vector store", "MariaDB 11.8 (native VECTOR, cosine, 1536 dims)"]],
            [4 * cm, 12 * cm])]

s += [Paragraph("2. Architecture", h1),
      P("The application has two flows:"),
      P("<b>Ingestion:</b> PDF upload -> PagePdfDocumentReader (one document per page) "
        "-> TokenTextSplitter (chunks) -> embedding via OpenAI -> stored in MariaDB vector store."),
      P("<b>Question answering:</b> question -> RetrievalAugmentationAdvisor retrieves the top 5 "
        "similar chunks -> chunks added to prompt -> OpenAI chat model answers using only that context."),
      C("Client --> DocumentController --> DocumentIngestionService --> VectorStore (MariaDB)\n"
        "Client --> DocumentController --> QuestionAnswerService  --> VectorStore + OpenAI LLM\n"
        "Client --> ChatController     --> ChatClient             --> OpenAI LLM")]

s += [Paragraph("3. Project Structure", h1),
      C("src/main/java/com/spring/ai/first_project\n"
        "  FirstProjectApplication.java\n"
        "  controller/\n"
        "    ChatController.java\n"
        "    DocumentController.java\n"
        "  service/\n"
        "    DocumentIngestionService.java\n"
        "    QuestionAnswerService.java\n"
        "src/main/resources/application.yaml\n"
        "docker/db/Dockerfile")]

s += [Paragraph("4. Components", h1),
      table([["Class", "Responsibility"],
             ["ChatController", "GET /chat?q=... sends the prompt directly to the LLM via ChatClient."],
             ["DocumentController", "POST /api/documents validates (non-empty, application/pdf) and "
                                    "ingests a PDF; GET /api/ask?q=... returns the answer as JSON."],
             ["DocumentIngestionService", "Reads PDF pages, splits into token chunks, tags each chunk "
                                          "with metadata 'source' (file name), stores in the vector store."],
             ["QuestionAnswerService", "ChatClient with a system prompt restricting answers to document "
                                       "context and a RetrievalAugmentationAdvisor (topK = 5). Replies "
                                       "'I could not find this in the uploaded documents.' when not found."]],
            [4.5 * cm, 11.5 * cm])]

s += [Paragraph("5. REST API", h1),
      table([["Method", "Endpoint", "Description"],
             ["GET", "/chat?q=...", "Direct LLM chat"],
             ["POST", "/api/documents", "Upload PDF (multipart field 'file'); returns file name and chunksStored"],
             ["GET", "/api/ask?q=...", "Answer a question from indexed documents"]],
            [2 * cm, 4.5 * cm, 9.5 * cm]),
      S(),
      C('curl "http://localhost:8080/chat?q=Hello"\n'
        'curl -F "file=@document.pdf" http://localhost:8080/api/documents\n'
        'curl "http://localhost:8080/api/ask?q=What is this document about?"'),
      P("Maximum upload size: 50 MB.")]

s += [Paragraph("6. Configuration", h1),
      P("Configured in src/main/resources/application.yaml:"),
      C("spring:\n"
        "  application:\n    name: docsqanda\n"
        "  ai:\n    openai:\n      api-key: ${OPENAI_API_KEY}\n"
        "    vectorstore:\n      mariadb:\n        initialize-schema: true\n"
        "        distance-type: COSINE\n        dimensions: 1536\n"
        "  servlet:\n    multipart:\n      max-file-size: 50MB\n      max-request-size: 50MB\n"
        "  datasource:\n    url: jdbc:mariadb://localhost:3308/springai"),
      P("Never commit API keys or passwords. Supply OPENAI_API_KEY (and database credentials) "
        "through environment variables.")]

s += [Paragraph("7. Database Setup (Docker)", h1),
      P("MariaDB 11.7+ is required for native VECTOR support."),
      C("docker build -t docsqanda-db docker/db\n"
        "docker run -d --name docsqanda-db -p 3308:3306 -v docsqanda-data:/var/lib/mysql docsqanda-db")]

s += [Paragraph("8. Build and Run", h1),
      C('$env:OPENAI_API_KEY="your-key"\n'
        ".\\gradlew.bat bootRun\n"
        ".\\gradlew.bat build\n"
        ".\\gradlew.bat test"),
      P("Prerequisites: JDK 21, running MariaDB on localhost:3308 with database 'springai', "
        "and an OpenAI API key.")]

SimpleDocTemplate("D:/spring-ai/docsqna/docs/docsqanda-documentation.pdf", pagesize=A4,
                  leftMargin=2 * cm, rightMargin=2 * cm, topMargin=2 * cm,
                  bottomMargin=2 * cm, title="docsqanda Documentation").build(s)
print("done")

