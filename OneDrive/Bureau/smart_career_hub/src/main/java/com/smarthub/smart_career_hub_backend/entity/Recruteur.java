package com.smarthub.smart_career_hub_backend.entity;

import jakarta.persistence.*;
import com.smarthub.smart_career_hub_backend.enums.Role;
import java.util.List;

@Entity
@Table(name = "recruteurs")
public class Recruteur extends Utilisateur {

    private String entreprise;
    private String poste;

    @OneToMany(mappedBy = "recruteur")
    private List<Offre> offres;

    // Constructors
    public Recruteur() {
        super();
    }

    public Recruteur(String nom, String prenom, String email, String motDePasse, String entreprise, String poste) {
        super(nom, prenom, email, motDePasse, Role.ROLE_RECRUTEUR);
        this.entreprise = entreprise;
        this.poste = poste;
    }

    // Getters and Setters
    public String getEntreprise() {
        return entreprise;
    }

    public void setEntreprise(String entreprise) {
        this.entreprise = entreprise;
    }

    public String getPoste() {
        return poste;
    }

    public void setPoste(String poste) {
        this.poste = poste;
    }

    public List<Offre> getOffres() {
        return offres;
    }

    public void setOffres(List<Offre> offres) {
        this.offres = offres;
    }
}
