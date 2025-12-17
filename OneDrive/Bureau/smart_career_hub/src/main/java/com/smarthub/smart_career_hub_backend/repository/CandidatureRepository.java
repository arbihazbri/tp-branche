package com.smarthub.smart_career_hub_backend.repository;

import com.smarthub.smart_career_hub_backend.entity.Candidature;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface CandidatureRepository extends JpaRepository<Candidature, Long> {
    // Tu peux ajouter des méthodes spécifiques ici si besoin, par exemple :
    // List<Candidature> findByChercheurEmploiId(Long chercheurId);
    // List<Candidature> findByOffreId(Long offreId);
}
