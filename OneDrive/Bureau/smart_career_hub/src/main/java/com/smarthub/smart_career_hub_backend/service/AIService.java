package com.smarthub.smart_career_hub_backend.service;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.*;
import org.springframework.scheduling.annotation.Async;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestTemplate;
import org.springframework.web.util.UriComponentsBuilder;

import java.util.Map;
import java.util.List;
import java.util.concurrent.CompletableFuture;
import java.util.HashMap;

@Service
public class AIService {

    private final String AI_SERVICE_BASE_URL = "http://localhost:5000/ai";

    @Autowired
    private RestTemplate restTemplate;

    /**
     * Matching IA entre une offre et des candidats
     */
    @Async
    public CompletableFuture<Map<String, Object>> matchCandidates(Long offreId, List<Long> candidateIds) {
        try {
            // Construction de la requête
            Map<String, Object> request = new HashMap<>();

            // Récupérer l'offre depuis la base (à adapter)
            Map<String, Object> offre = Map.of(
                    "id", offreId,
                    "titre", "Développeur Java", // À remplacer par les vraies données
                    "description", "Poste de développeur Java Spring Boot"
            );

            // Récupérer les candidats depuis la base (à adapter)
            List<Map<String, Object>> candidates = List.of(
                    Map.of(
                            "id", 1L,
                            "nom", "Dupont",
                            "prenom", "Jean",
                            "competences", List.of("Java", "Spring Boot", "SQL")
                    )
            );

            request.put("offre", offre);
            request.put("candidates", candidates);

            // Headers avec encodage UTF-8
            HttpHeaders headers = new HttpHeaders();
            headers.setContentType(MediaType.APPLICATION_JSON);
            headers.set("charset", "utf-8");

            HttpEntity<Map<String, Object>> entity = new HttpEntity<>(request, headers);

            // Appel au service Flask IA
            ResponseEntity<Map> response = restTemplate.postForEntity(
                    AI_SERVICE_BASE_URL + "/match-candidates",
                    entity,
                    Map.class
            );

            return CompletableFuture.completedFuture(response.getBody());

        } catch (Exception e) {
            // Fallback en cas d'erreur
            return CompletableFuture.completedFuture(Map.of(
                    "success", false,
                    "error", "Service IA indisponible: " + e.getMessage(),
                    "results", List.of()
            ));
        }
    }

    /**
     * Analyse IA d'un profil candidat basée sur des IDs (exemple simplifié)
     */
    @Async
    public CompletableFuture<Map<String, Object>> analyzeCandidateProfile(Long candidateId, Long offreId) {
        try {
            Map<String, Object> request = new HashMap<>();

            // Données du candidat (à récupérer de la base)
            Map<String, Object> candidateProfile = Map.of(
                    "id", candidateId,
                    "nom", "Dupont",
                    "prenom", "Jean",
                    "competences", List.of("Java", "Spring Boot", "Docker"),
                    "description", "Développeur expérimenté avec 5 ans d'expérience"
            );

            // Exigences de l'offre (à récupérer de la base)
            Map<String, Object> offreRequirements = Map.of(
                    "id", offreId,
                    "titre", "Développeur Java Senior",
                    "description", "Poste senior nécessitant Java Spring Boot"
            );

            request.put("candidate_profile", candidateProfile);
            request.put("offre_requirements", offreRequirements);

            HttpHeaders headers = new HttpHeaders();
            headers.setContentType(MediaType.APPLICATION_JSON);
            headers.set("charset", "utf-8");

            HttpEntity<Map<String, Object>> entity = new HttpEntity<>(request, headers);

            ResponseEntity<Map> response = restTemplate.postForEntity(
                    AI_SERVICE_BASE_URL + "/analyze-profile",
                    entity,
                    Map.class
            );

            return CompletableFuture.completedFuture(response.getBody());

        } catch (Exception e) {
            return CompletableFuture.completedFuture(Map.of(
                    "success", false,
                    "error", "Service IA indisponible"
            ));
        }
    }

    /**
     * Analyse IA d'un profil à partir d'un payload complet (utilisé par le frontend IA)
     */
    @Async
    public CompletableFuture<Map<String, Object>> analyzeProfile(Map<String, Object> payload) {
        try {
            HttpHeaders headers = new HttpHeaders();
            headers.setContentType(MediaType.APPLICATION_JSON);
            headers.set("charset", "utf-8");

            HttpEntity<Map<String, Object>> entity = new HttpEntity<>(payload, headers);

            ResponseEntity<Map> response = restTemplate.postForEntity(
                    AI_SERVICE_BASE_URL + "/analyze-profile",
                    entity,
                    Map.class
            );

            return CompletableFuture.completedFuture(response.getBody());

        } catch (Exception e) {
            return CompletableFuture.completedFuture(Map.of(
                    "success", false,
                    "error", "Service IA indisponible: " + e.getMessage()
            ));
        }
    }

    /**
     * Détection de fraude sur un profil
     */
    @Async
    public CompletableFuture<Map<String, Object>> detectFraud(Long candidateId) {
        try {
            Map<String, Object> request = new HashMap<>();

            Map<String, Object> candidateProfile = Map.of(
                    "id", candidateId,
                    "nom", "Dupont",
                    "prenom", "Jean",
                    "competences", List.of("Java", "Spring Boot", "Docker", "Kubernetes", "AWS", "Azure"),
                    "description", "Expert exceptionnel dans tous les domaines",
                    "age", 22
            );

            request.put("candidate_profile", candidateProfile);

            HttpHeaders headers = new HttpHeaders();
            headers.setContentType(MediaType.APPLICATION_JSON);
            headers.set("charset", "utf-8");

            HttpEntity<Map<String, Object>> entity = new HttpEntity<>(request, headers);

            ResponseEntity<Map> response = restTemplate.postForEntity(
                    AI_SERVICE_BASE_URL + "/detect-fraud",
                    entity,
                    Map.class
            );

            return CompletableFuture.completedFuture(response.getBody());

        } catch (Exception e) {
            return CompletableFuture.completedFuture(Map.of(
                    "success", false,
                    "error", "Service IA indisponible"
            ));
        }
    }

    /**
     * Génération de rapport IA complet
     */
    @Async
    public CompletableFuture<Map<String, Object>> generateReport(Long candidateId, Long offreId) {
        try {
            Map<String, Object> request = new HashMap<>();

            Map<String, Object> candidateProfile = Map.of(
                    "id", candidateId,
                    "nom", "Dupont",
                    "prenom", "Jean",
                    "competences", List.of("Java", "Spring Boot", "Microservices")
            );

            Map<String, Object> offre = Map.of(
                    "id", offreId,
                    "titre", "Développeur Java Backend",
                    "description", "Poste de développeur backend Java"
            );

            Map<String, Object> matchData = Map.of(
                    "match_score", 0.85,
                    "overall_score", 0.82
            );

            request.put("candidate_profile", candidateProfile);
            request.put("offre", offre);
            request.put("match_data", matchData);

            HttpHeaders headers = new HttpHeaders();
            headers.setContentType(MediaType.APPLICATION_JSON);
            headers.set("charset", "utf-8");

            HttpEntity<Map<String, Object>> entity = new HttpEntity<>(request, headers);

            ResponseEntity<Map> response = restTemplate.postForEntity(
                    AI_SERVICE_BASE_URL + "/generate-report",
                    entity,
                    Map.class
            );

            return CompletableFuture.completedFuture(response.getBody());

        } catch (Exception e) {
            return CompletableFuture.completedFuture(Map.of(
                    "success", false,
                    "error", "Service IA indisponible"
            ));
        }
    }

    /**
     * Vérification de la santé du service IA
     */
    public Map<String, Object> checkHealth() {
        try {
            ResponseEntity<Map> response = restTemplate.getForEntity(
                    AI_SERVICE_BASE_URL + "/health",
                    Map.class
            );
            return response.getBody();
        } catch (Exception e) {
            return Map.of(
                    "status", "unhealthy",
                    "error", "Service IA inaccessible: " + e.getMessage()
            );
        }
    }
}