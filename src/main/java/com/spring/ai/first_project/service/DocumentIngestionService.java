package com.spring.ai.first_project.service;

import java.util.List;

import org.springframework.ai.document.Document;
import org.springframework.ai.reader.pdf.PagePdfDocumentReader;
import org.springframework.ai.transformer.splitter.TokenTextSplitter;
import org.springframework.ai.vectorstore.VectorStore;
import org.springframework.core.io.ByteArrayResource;
import org.springframework.stereotype.Service;
import org.springframework.web.multipart.MultipartFile;

@Service
public class DocumentIngestionService {

    private final VectorStore vectorStore;

    public DocumentIngestionService(VectorStore vectorStore) {
        this.vectorStore = vectorStore;
    }

    /** Reads the PDF, splits it into chunks, embeds them and stores them in MariaDB. */
    public int ingest(MultipartFile file) throws Exception {
        String filename = file.getOriginalFilename() == null ? "unknown.pdf" : file.getOriginalFilename();

        ByteArrayResource resource = new ByteArrayResource(file.getBytes()) {
            @Override
            public String getFilename() {
                return filename;
            }
        };

        List<Document> pages = new PagePdfDocumentReader(resource).get();
        List<Document> chunks = TokenTextSplitter.builder().build().apply(pages);

        chunks.forEach(chunk -> chunk.getMetadata().put("source", filename));
        vectorStore.add(chunks);
        return chunks.size();
    }
}
