package com.smarthub.smart_career_hub_backend.controller;

import com.smarthub.smart_career_hub_backend.entity.ChercheurEmploi;
import com.smarthub.smart_career_hub_backend.service.ChercheurEmploiService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Optional;

@RestController
@RequestMapping("/api/chercheur")
public class ChercheurController {

    @Autowired
    private ChercheurEmploiService chercheurEmploiService;

    @GetMapping
    public List<ChercheurEmploi> getAll() {
        return chercheurEmploiService.getAllChercheurs();
    }

    @GetMapping("/{id}")
    public Optional<ChercheurEmploi> getById(@PathVariable Long id) {
        return chercheurEmploiService.getChercheurById(id);
    }

    @PostMapping
    public ChercheurEmploi create(@RequestBody ChercheurEmploi chercheur) {
        return chercheurEmploiService.createChercheur(chercheur);
    }

    @PutMapping("/{id}")
    public int update(@PathVariable Long id, @RequestBody ChercheurEmploi chercheur) {
        Object chercheurService = null;
        return chercheurService.hashCode();
    }

    @DeleteMapping("/{id}")
    public void delete(@PathVariable Long id) {
        ChercheurEmploiService chercheurService;
        chercheurEmploiService.deleteChercheur(id);
    }
}