package com.smarthub.smart_career_hub_backend.controller;
import com.smarthub.smart_career_hub_backend.entity.Administrateur;
import com.smarthub.smart_career_hub_backend.service.AdministrateurService;
import com.smarthub.smart_career_hub_backend.service.AdministrateurService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;
@RestController
@RequestMapping("/api/admins")
public class AdministrateurController {
    private final AdministrateurService service;
    public AdministrateurController(AdministrateurService service) {
        this.service = service;
    }
    @GetMapping
    public List<Administrateur> all() {
        return service.getAllAdmins();
    }
    @PostMapping
    public Administrateur create(@RequestBody Administrateur admin) {
        return service.ajouterAdministrateur(admin);
    }
}
