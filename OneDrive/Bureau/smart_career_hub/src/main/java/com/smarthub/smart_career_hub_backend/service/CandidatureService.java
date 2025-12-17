package com.smarthub.smart_career_hub_backend.service;

import com.smarthub.smart_career_hub_backend.entity.Candidature;
import com.smarthub.smart_career_hub_backend.entity.ChercheurEmploi;
import com.smarthub.smart_career_hub_backend.entity.Offre;
import com.smarthub.smart_career_hub_backend.enums.StatutCandidature;
import com.smarthub.smart_career_hub_backend.repository.CandidatureRepository;
import com.smarthub.smart_career_hub_backend.repository.ChercheurEmploiRepository;
import com.smarthub.smart_career_hub_backend.repository.OffreRepository;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.Objects;
import java.util.Optional;

@Service
public class CandidatureService {

    private final CandidatureRepository candidatureRepository;
    private final ChercheurEmploiRepository chercheurEmploiRepository;
    private final OffreRepository offreRepository;

    public CandidatureService(CandidatureRepository candidatureRepository,
                              ChercheurEmploiRepository chercheurEmploiRepository,
                              OffreRepository offreRepository) {
        this.candidatureRepository = candidatureRepository;
        this.chercheurEmploiRepository = chercheurEmploiRepository;
        this.offreRepository = offreRepository;
    }

    // =========================
    // Gestion Candidature
    // =========================

    public List<Candidature> getAllCandidatures() {
        return candidatureRepository.findAll();
    }

    public Optional<Candidature> getCandidatureById(Long id) {
        return candidatureRepository.findById(id);
    }

    public Candidature ajouterCandidature(Long chercheurId, Long offreId) {
        ChercheurEmploi chercheur = chercheurEmploiRepository.findById(chercheurId)
                .orElseThrow(() -> new RuntimeException("Chercheur non trouvé"));
        Offre offre = offreRepository.findById(offreId)
                .orElseThrow(() -> new RuntimeException("Offre non trouvée"));

        Candidature candidature = new Candidature();
        candidature.setChercheurEmploi(chercheur);
        candidature.setOffre(offre);
        candidature.setStatut(StatutCandidature.EN_ATTENTE);

        return candidatureRepository.save(candidature);
    }

    public Candidature updateStatut(Long candidatureId, StatutCandidature statut) {
        Candidature candidature = candidatureRepository.findById(candidatureId)
                .orElseThrow(() -> new RuntimeException("Candidature non trouvée"));
        candidature.setStatut(statut);
        return candidatureRepository.save(candidature);
    }

    public void deleteCandidature(Long id) {
        candidatureRepository.deleteById(id);
    }

    // =========================
    // Méthodes utiles
    // =========================

    public List<Candidature> getCandidaturesByChercheur(Long chercheurId) {
        ChercheurEmploi chercheur = chercheurEmploiRepository.findById(chercheurId)
                .orElseThrow(() -> new RuntimeException("Chercheur non trouvé"));
        return candidatureRepository.findAll().stream()
                .filter(c -> Objects.equals(c.getChercheurEmploi().getId(), chercheurId))
                .toList();
    }

    public List<Candidature> getCandidaturesByOffre(Long offreId) {
        Offre offre = offreRepository.findById(offreId)
                .orElseThrow(() -> new RuntimeException("Offre non trouvée"));
        return candidatureRepository.findAll().stream()
                .filter(c -> Objects.equals(c.getOffre().getId(), offreId))
                .toList();
    }
}
