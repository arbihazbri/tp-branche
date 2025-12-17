package com.smarthub.smart_career_hub_backend.entity;

import jakarta.persistence.*;

@Entity
@Table(name = "coaching")
public class Coaching {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String conseil;

    @ManyToOne
    @JoinColumn(name = "chercheur_id")
    private ChercheurEmploi chercheurEmploi;

    // --- Getters ---
    public Long getId() {
        return id;
    }

    public String getConseil() {
        return conseil;
    }

    public ChercheurEmploi getChercheurEmploi() {
        return chercheurEmploi;
    }

    // --- Setters ---
    public void setConseil(String conseil) {
        this.conseil = conseil;
    }

    public void setChercheurEmploi(ChercheurEmploi chercheurEmploi) {
        this.chercheurEmploi = chercheurEmploi;
    }
}

