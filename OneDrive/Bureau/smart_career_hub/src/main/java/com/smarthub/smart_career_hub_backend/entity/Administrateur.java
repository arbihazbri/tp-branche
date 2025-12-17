package com.smarthub.smart_career_hub_backend.entity;

import com.smarthub.smart_career_hub_backend.enums.Role;
import jakarta.persistence.*;
import java.util.List;

@Entity
@Table(name = "administrateurs")
public class Administrateur extends Utilisateur {

    @OneToMany(mappedBy = "administrateur", cascade = CascadeType.ALL, orphanRemoval = true)
    private List<Notification> notifications;

    //  Constructeurs
    public Administrateur() {
        // Par défaut, rôle administrateur
        setRole(Role.ROLE_ADMIN);
    }

    public Administrateur(String nom, String prenom, String email, String motDePasse) {
        super(nom, prenom, email, motDePasse, Role.ROLE_ADMIN);
    }

    //  Getters & Setters
    public List<Notification> getNotifications() {
        return notifications;
    }

    public void setNotifications(List<Notification> notifications) {
        this.notifications = notifications;
    }

    @Override
    public void setRole(Role role) {
        super.setRole(role);
    }

    //  Optionnel : méthode utilitaire
    @Override
    public String toString() {
        return "Administrateur{" +
                "id=" + getId() +
                ", nom='" + getNom() + '\'' +
                ", prenom='" + getPrenom() + '\'' +
                ", email='" + getEmail() + '\'' +
                ", role=" + getRole() +
                '}';
    }
}
