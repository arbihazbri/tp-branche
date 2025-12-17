package com.smarthub.smart_career_hub_backend.controller;
import com.smarthub.smart_career_hub_backend.entity.Utilisateur;
import com.smarthub.smart_career_hub_backend.service.UtilisateurService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;
@RestController
@RequestMapping("/api/utilisateurs")
public class UtilisateurController {
    private final UtilisateurService service;
    public UtilisateurController(UtilisateurService service) {
        this.service = service;
    }
    @GetMapping
    public List<Utilisateur> all() {
        return service.getAllUtilisateurs();
    }
    @GetMapping("/{id}")
    public ResponseEntity<Utilisateur> getById(@PathVariable Long id) {
        return service.getUtilisateurById(id)
                .map(ResponseEntity::ok)
                .orElse(ResponseEntity.notFound().build());
    }
    @PostMapping
    public Utilisateur create(@RequestBody Utilisateur utilisateur) {
        return service.ajouterUtilisateur(utilisateur);
    }
    @DeleteMapping("/{id}")
    public ResponseEntity<Void> delete(@PathVariable Long id) {
        service.deleteUtilisateur(id);
        return ResponseEntity.noContent().build();
    }
}
