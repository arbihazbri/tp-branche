package com.smarthub.smart_career_hub_backend.entity;

import jakarta.persistence.*;

@Entity
@Table(name = "quiz")
public class Quiz {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String titre;

    @ManyToOne
    @JoinColumn(name = "chercheur_id")
    private ChercheurEmploi chercheurEmploi;

    public void setChercheurEmploi(ChercheurEmploi chercheur) {
    }

    public Object getTitre() {
        return null;
    }

    public void setTitre(Object titre) {
    }

    // Getters et Setters
}

