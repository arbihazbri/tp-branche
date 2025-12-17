package com.smarthub.smart_career_hub_backend.entity;

import jakarta.persistence.*;
import java.util.List;
import com.smarthub.smart_career_hub_backend.enums.StatutOffre;

@Entity
@Table(name = "offres")
public class Offre {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String titre;
    private String description;

    @Enumerated(EnumType.STRING)
    private StatutOffre statut;

    @ManyToOne
    @JoinColumn(name = "recruteur_id")
    private Recruteur recruteur;

    @OneToMany(mappedBy = "offre")
    private List<Candidature> candidatures;

    // ✅ Constructeurs (optionnels)
    public Offre() {}

    public Offre(String titre, String description, StatutOffre statut, Recruteur recruteur) {
        this.titre = titre;
        this.description = description;
        this.statut = statut;
        this.recruteur = recruteur;
    }

    // ✅ Getters et Setters corrects
    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public String getTitre() {
        return titre;
    }

    public void setTitre(String titre) {
        this.titre = titre;
    }

    public String getDescription() {
        return description;
    }

    public void setDescription(String description) {
        this.description = description;
    }

    public StatutOffre getStatut() {
        return statut;
    }

    public void setStatut(StatutOffre statut) {
        this.statut = statut;
    }

    public Recruteur getRecruteur() {
        return recruteur;
    }

    public void setRecruteur(Recruteur recruteur) {
        this.recruteur = recruteur;
    }

    public List<Candidature> getCandidatures() {
        return candidatures;
    }

    public void setCandidatures(List<Candidature> candidatures) {
        this.candidatures = candidatures;
    }
}