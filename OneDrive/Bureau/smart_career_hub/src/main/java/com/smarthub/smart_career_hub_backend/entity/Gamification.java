package com.smarthub.smart_career_hub_backend.entity;

import jakarta.persistence.*;
import java.time.LocalDate;

@Entity
@Table(name = "gamifications")
public class Gamification {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String type;          // Exemple : Badge, Points, Niveau
    private Integer points;       // Points gagnés par le chercheur
    private String description;
    private LocalDate dateObtention;

    @ManyToOne
    @JoinColumn(name = "chercheur_id")
    private ChercheurEmploi chercheurEmploi;

    // Getters et Setters
    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public String getType() {
        return type;
    }

    public void setType(String type) {
        this.type = type;
    }

    public Integer getPoints() {
        return points;
    }

    public void setPoints(Integer points) {
        this.points = points;
    }

    public String getDescription() {
        return description;
    }

    public void setDescription(String description) {
        this.description = description;
    }

    public LocalDate getDateObtention() {
        return dateObtention;
    }

    public void setDateObtention(LocalDate dateObtention) {
        this.dateObtention = dateObtention;
    }

    public ChercheurEmploi getChercheurEmploi() {
        return chercheurEmploi;
    }

    public void setChercheurEmploi(ChercheurEmploi chercheurEmploi) {
        this.chercheurEmploi = chercheurEmploi;
    }

    public void setBadge(String débutant) {
    }
}
