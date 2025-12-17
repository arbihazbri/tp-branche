package com.smarthub.smart_career_hub_backend.controller;
import com.smarthub.smart_career_hub_backend.entity.Offre;
import com.smarthub.smart_career_hub_backend.service.OffreService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController
@RequestMapping("/api/offres")
public class OffreController {
    private final OffreService service;
    public OffreController(OffreService service) {
        this.service = service;
    }
    @GetMapping
    public List<Offre> all() {
        return service.getAllOffres();
    }
    @GetMapping("/{id}")
    public ResponseEntity<Offre> getById(@PathVariable Long id) {
        return service.getOffreById(id)
                .map(ResponseEntity::ok)
                .orElse(ResponseEntity.notFound().build());
    }
    @PostMapping
    public Offre create(@RequestBody Offre offre) {
        return service.ajouterOffre(offre);
    }
    @DeleteMapping("/{id}")
    public ResponseEntity<Void> delete(@PathVariable Long id) {
        service.deleteOffre(id);
        return ResponseEntity.noContent().build();
    }

}
