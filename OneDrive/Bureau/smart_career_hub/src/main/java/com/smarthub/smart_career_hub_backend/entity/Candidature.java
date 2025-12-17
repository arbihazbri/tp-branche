package com.smarthub.smart_career_hub_backend.entity;

import jakarta.persistence.*;
import com.smarthub.smart_career_hub_backend.enums.StatutCandidature;

@Entity
@Table(name = "candidatures")
public class Candidature {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne
    @JoinColumn(name = "chercheur_id")
    private ChercheurEmploi chercheurEmploi;

    @ManyToOne
    @JoinColumn(name = "offre_id")
    private Offre offre;

    @Enumerated(EnumType.STRING)
    private StatutCandidature statut;

    // --- Getters ---
    public ChercheurEmploi getChercheurEmploi() {
        return chercheurEmploi;
    }

    public Offre getOffre() {
        return offre;
    }

    public StatutCandidature getStatut() {
        return statut;
    }

    public Long getId() {
        return id;
    }

    // --- Setters ---
    public void setChercheurEmploi(ChercheurEmploi chercheurEmploi) {
        this.chercheurEmploi = chercheurEmploi;
    }

    public void setOffre(Offre offre) {
        this.offre = offre;
    }

    public void setStatut(StatutCandidature statut) {
        this.statut = statut;
    }
}

