package com.smarthub.smart_career_hub_backend.entity;

import jakarta.persistence.*;
import com.smarthub.smart_career_hub_backend.enums.TypeNotification;

@Entity
@Table(name = "notifications")
public class Notification {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String message;

    @Enumerated(EnumType.STRING)
    private TypeNotification type;

    @ManyToOne
    @JoinColumn(name = "admin_id")
    private Administrateur administrateur;

    // --- Getters ---
    public Long getId() {
        return id;
    }

    public String getMessage() {
        return message;
    }

    public TypeNotification getType() {
        return type;
    }

    public Administrateur getAdministrateur() {
        return administrateur;
    }

    // --- Setters ---
    public void setMessage(String message) {
        this.message = message;
    }

    public void setType(TypeNotification type) {
        this.type = type;
    }

    public void setAdministrateur(Administrateur administrateur) {
        this.administrateur = administrateur;
    }
}


