package com.smarthub.smart_career_hub_backend.config;

import com.smarthub.smart_career_hub_backend.entity.Recruteur;
import com.smarthub.smart_career_hub_backend.repository.RecruteurRepository;
import org.springframework.boot.CommandLineRunner;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Component;

@Component
public class DataInitializer implements CommandLineRunner {

    private final RecruteurRepository recruteurRepository;
    private final PasswordEncoder passwordEncoder;

    public DataInitializer(RecruteurRepository recruteurRepository, PasswordEncoder passwordEncoder) {
        this.recruteurRepository = recruteurRepository;
        this.passwordEncoder = passwordEncoder;
    }

    @Override
    public void run(String... args) throws Exception {
        // Créer un recruteur de test s'il n'existe pas
        if (recruteurRepository.findByEmail("recruteur@test.com").isEmpty()) {
            Recruteur recruteur = new Recruteur();
            recruteur.setNom("Test");
            recruteur.setPrenom("Recruteur");
            recruteur.setEmail("recruteur@test.com");
            recruteur.setMotDePasse(passwordEncoder.encode("password123"));
            recruteur.setEntreprise("Test Company");
            recruteur.setPoste("Responsable Recrutement");

            recruteurRepository.save(recruteur);
            System.out.println("✅ Recruteur de test créé: recruteur@test.com / password123");
        }
    }
}