package com.smarthub.smart_career_hub_backend.controller;
import com.smarthub.smart_career_hub_backend.entity.Recruteur;
import com.smarthub.smart_career_hub_backend.service.RecruteurService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;
@RestController
@RequestMapping("/api/recruteurs")
public class RecruteurController {
    private final RecruteurService service;
    public RecruteurController(RecruteurService service) {
        this.service = service;
    }
    @GetMapping
    public List<Recruteur> all() {
        return service.getAllRecruteurs();
    }
    @GetMapping("/{id}")
    public ResponseEntity<Recruteur> getById(@PathVariable Long id) {
        return service.getRecruteurById(id)
                .map(ResponseEntity::ok)
                .orElse(ResponseEntity.notFound().build());
    }
    @PostMapping
    public Recruteur create(@RequestBody Recruteur recruteur) {
        return service.ajouterRecruteur(recruteur);
    }
    @DeleteMapping("/{id}")
    public ResponseEntity<Void> delete(@PathVariable Long id) {
        service.deleteRecruteur(id);
        return ResponseEntity.noContent().build();
    }
}
