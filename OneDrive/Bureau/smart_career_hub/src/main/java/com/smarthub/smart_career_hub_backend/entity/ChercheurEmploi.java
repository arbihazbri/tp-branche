package com.smarthub.smart_career_hub_backend.entity;

import com.smarthub.smart_career_hub_backend.enums.Role;
import jakarta.persistence.*;
import java.util.List;

@Entity
@Table(name = "chercheurs")
public class ChercheurEmploi extends Utilisateur {

    @OneToMany(mappedBy = "chercheurEmploi", cascade = CascadeType.ALL, orphanRemoval = true)
    private List<Quiz> quizList;

    @OneToMany(mappedBy = "chercheurEmploi", cascade = CascadeType.ALL, orphanRemoval = true)
    private List<Coaching> coachings;

    //  Constructeur par défaut
    public ChercheurEmploi() {
        // Par défaut, un chercheur d’emploi a le rôle CANDIDAT
        setRole(Role.ROLE_CANDIDAT);
    }

    //  Constructeur personnalisé
    public ChercheurEmploi(String nom, String prenom, String email, String motDePasse) {
        super(nom, prenom, email, motDePasse, Role.ROLE_CANDIDAT);
    }

    //  Getters et Setters
    public List<Quiz> getQuizList() {
        return quizList;
    }

    public void setQuizList(List<Quiz> quizList) {
        this.quizList = quizList;
    }

    public List<Coaching> getCoachings() {
        return coachings;
    }

    public void setCoachings(List<Coaching> coachings) {
        this.coachings = coachings;
    }
}
