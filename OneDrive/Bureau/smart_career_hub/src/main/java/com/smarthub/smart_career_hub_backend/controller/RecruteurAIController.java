package com.smarthub.smart_career_hub_backend.controller;

import com.smarthub.smart_career_hub_backend.service.AIService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;
import java.util.concurrent.CompletableFuture;

@RestController
@RequestMapping("/api/recruteur/ai")
@CrossOrigin(origins = "*")
public class RecruteurAIController {

    @Autowired
    private AIService aiService;

    /**
     * Endpoint pour le matching IA des candidats
     */
    @PostMapping("/match-candidates")
    public CompletableFuture<ResponseEntity<Map<String, Object>>> matchCandidates(
            @RequestParam Long offreId,
            @RequestBody List<Long> candidateIds) {

        return aiService.matchCandidates(offreId, candidateIds)
                .thenApply(ResponseEntity::ok)
                .exceptionally(e ->
                        ResponseEntity.badRequest().body(
                                Map.of("error", "Erreur lors du matching IA: " + e.getMessage())
                        )
                );
    }

    /**
     * Endpoint pour l'analyse IA d'un candidat
     */
    @GetMapping("/analyze-candidate")
    public CompletableFuture<ResponseEntity<Map<String, Object>>> analyzeCandidate(
            @RequestParam Long candidateId,
            @RequestParam Long offreId) {

        return aiService.analyzeCandidateProfile(candidateId, offreId)
                .thenApply(ResponseEntity::ok)
                .exceptionally(e ->
                        ResponseEntity.badRequest().body(
                                Map.of("error", "Erreur lors de l'analyse IA: " + e.getMessage())
                        )
                );
    }

    /**
     * Endpoint pour l'analyse de profil avec un payload complet (utilisé par le frontend IA)
     */
    @PostMapping("/analyze-profile")
    public CompletableFuture<ResponseEntity<Map<String, Object>>> analyzeProfile(
            @RequestBody Map<String, Object> payload) {

        return aiService.analyzeProfile(payload)
                .thenApply(ResponseEntity::ok)
                .exceptionally(e ->
                        ResponseEntity.badRequest().body(
                                Map.of("error", "Erreur lors de l'analyse de profil IA: " + e.getMessage())
                        )
                );
    }

    /**
     * Endpoint pour la détection de fraude
     */
    @GetMapping("/detect-fraud")
    public CompletableFuture<ResponseEntity<Map<String, Object>>> detectFraud(@RequestParam Long candidateId) {
        return aiService.detectFraud(candidateId)
                .thenApply(ResponseEntity::ok)
                .exceptionally(e ->
                        ResponseEntity.badRequest().body(
                                Map.of("error", "Erreur lors de la détection de fraude: " + e.getMessage())
                        )
                );
    }

    /**
     * Endpoint pour la génération de rapport
     */
    @GetMapping("/generate-report")
    public CompletableFuture<ResponseEntity<Map<String, Object>>> generateReport(
            @RequestParam Long candidateId,
            @RequestParam Long offreId) {

        return aiService.generateReport(candidateId, offreId)
                .thenApply(ResponseEntity::ok)
                .exceptionally(e ->
                        ResponseEntity.badRequest().body(
                                Map.of("error", "Erreur lors de la génération du rapport: " + e.getMessage())
                        )
                );
    }

    /**
     * Vérification de la santé du service IA
     */
    @GetMapping("/health")
    public ResponseEntity<?> checkAIHealth() {
        Map<String, Object> healthStatus = aiService.checkHealth();
        return ResponseEntity.ok(healthStatus);
    }
}