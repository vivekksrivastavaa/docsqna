package com.spring.ai.first_project.controller;

import java.util.Map;

import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.multipart.MultipartFile;

import com.spring.ai.first_project.service.DocumentIngestionService;
import com.spring.ai.first_project.service.QuestionAnswerService;

@RestController
@RequestMapping("/api")
public class DocumentController {

    private final DocumentIngestionService ingestionService;
    private final QuestionAnswerService questionAnswerService;

    public DocumentController(DocumentIngestionService ingestionService,
                              QuestionAnswerService questionAnswerService) {
        this.ingestionService = ingestionService;
        this.questionAnswerService = questionAnswerService;
    }

    @PostMapping(value = "/documents", consumes = MediaType.MULTIPART_FORM_DATA_VALUE)
    public ResponseEntity<Map<String, Object>> upload(@RequestParam("file") MultipartFile file) throws Exception {
        if (file.isEmpty() || !"application/pdf".equalsIgnoreCase(file.getContentType())) {
            return ResponseEntity.badRequest().body(Map.of("error", "Please upload a non-empty PDF file"));
        }
        int chunks = ingestionService.ingest(file);
        return ResponseEntity.ok(Map.of("file", file.getOriginalFilename(), "chunksStored", chunks));
    }

    @GetMapping("/ask")
    public ResponseEntity<Map<String, String>> ask(@RequestParam("q") String question) {
        return ResponseEntity.ok(Map.of("question", question, "answer", questionAnswerService.ask(question)));
    }
}
