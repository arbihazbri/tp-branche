package com.smarthub.smart_career_hub_backend.controller;
import com.smarthub.smart_career_hub_backend.entity.Candidature;
import com.smarthub.smart_career_hub_backend.enums.StatutCandidature;
import com.smarthub.smart_career_hub_backend.service.CandidatureService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;
@RestController
@RequestMapping("/api/candidatures")
public class CandidatureController {
    private final CandidatureService service;
    public CandidatureController(CandidatureService service) {
        this.service = service;
    }
    @GetMapping
    public List<Candidature> all() {
        return service.getAllCandidatures();
    }
    @GetMapping("/{id}")
    public ResponseEntity<Candidature> getById(@PathVariable Long id) {
        return service.getCandidatureById(id)
                .map(ResponseEntity::ok)
                .orElse(ResponseEntity.notFound().build());
    }
    @PostMapping
    public Candidature create(@RequestParam Long chercheurId, @RequestParam Long offreId) {
        return service.ajouterCandidature(chercheurId, offreId);
    }
    @PutMapping("/{id}/statut")
    public ResponseEntity<Candidature> updateStatut(@PathVariable Long id, @RequestBody StatutCandidature statut) {
        return ResponseEntity.ok(service.updateStatut(id, statut));
    }
    @DeleteMapping("/{id}")
    public ResponseEntity<Void> delete(@PathVariable Long id) {
        service.deleteCandidature(id);
        return ResponseEntity.noContent().build();
    }
}