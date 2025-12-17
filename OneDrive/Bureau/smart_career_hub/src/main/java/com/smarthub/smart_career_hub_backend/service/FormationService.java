package com.smarthub.smart_career_hub_backend.service;

import com.smarthub.smart_career_hub_backend.entity.ChercheurEmploi;
import com.smarthub.smart_career_hub_backend.entity.Formation;
import com.smarthub.smart_career_hub_backend.repository.ChercheurEmploiRepository;
import com.smarthub.smart_career_hub_backend.repository.FormationRepository;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.Optional;

@Service
public class FormationService {

    private final FormationRepository formationRepository;
    private final ChercheurEmploiRepository chercheurEmploiRepository;

    public FormationService(FormationRepository formationRepository,
                            ChercheurEmploiRepository chercheurEmploiRepository) {
        this.formationRepository = formationRepository;
        this.chercheurEmploiRepository = chercheurEmploiRepository;
    }

    // =========================
    // Gestion Formation
    // =========================

    public List<Formation> getAllFormations() {
        return formationRepository.findAll();
    }

    public Optional<Formation> getFormationById(Long id) {
        return formationRepository.findById(id);
    }

    public Formation ajouterFormation(Formation formation) {
        return formationRepository.save(formation);
    }

    public Formation inscrireChercheur(Long formationId, Long chercheurId) {
        Formation formation = formationRepository.findById(formationId)
                .orElseThrow(() -> new RuntimeException("Formation non trouvée"));
        ChercheurEmploi chercheur = chercheurEmploiRepository.findById(chercheurId)
                .orElseThrow(() -> new RuntimeException("Chercheur non trouvé"));

        formation.getParticipants().add(chercheur);
        return formationRepository.save(formation);
    }

    public void deleteFormation(Long id) {
        formationRepository.deleteById(id);
    }

    // =========================
    // Méthodes utiles
    // =========================

    public List<ChercheurEmploi> getParticipants(Long formationId) {
        Formation formation = formationRepository.findById(formationId)
                .orElseThrow(() -> new RuntimeException("Formation non trouvée"));
        return formation.getParticipants();
    }
}
