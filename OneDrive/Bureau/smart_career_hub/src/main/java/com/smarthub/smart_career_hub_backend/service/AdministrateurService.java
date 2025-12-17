package com.smarthub.smart_career_hub_backend.service;

import com.smarthub.smart_career_hub_backend.entity.Administrateur;
import com.smarthub.smart_career_hub_backend.entity.Notification;
import com.smarthub.smart_career_hub_backend.repository.AdministrateurRepository;
import com.smarthub.smart_career_hub_backend.repository.NotificationRepository;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.Optional;

@Service
public class AdministrateurService {

    private final AdministrateurRepository administrateurRepository;
    private final NotificationRepository notificationRepository;

    public AdministrateurService(AdministrateurRepository administrateurRepository,
                                 NotificationRepository notificationRepository) {
        this.administrateurRepository = administrateurRepository;
        this.notificationRepository = notificationRepository;
    }

    // Ajouter un nouvel administrateur
    public Administrateur ajouterAdmin(Administrateur admin) {
        return administrateurRepository.save(admin);
    }

    // Lister tous les administrateurs
    public List<Administrateur> getAllAdmins() {
        return administrateurRepository.findAll();
    }

    // Récupérer un administrateur par id
    public Optional<Administrateur> getAdminById(Long id) {
        return administrateurRepository.findById(id);
    }

    // Supprimer un administrateur
    public void deleteAdmin(Long id) {
        administrateurRepository.deleteById(id);
    }

    // Ajouter une notification pour un administrateur
    public Notification ajouterNotification(Long adminId, Notification notification) {
        Administrateur admin = administrateurRepository.findById(adminId)
                .orElseThrow(() -> new RuntimeException("Administrateur non trouvé"));
        notification.setAdministrateur(admin);
        return notificationRepository.save(notification);
    }

    // Lister les notifications d’un administrateur
    public List<Notification> getNotificationsByAdmin(Long adminId) {
        Administrateur admin = administrateurRepository.findById(adminId)
                .orElseThrow(() -> new RuntimeException("Administrateur non trouvé"));
        return admin.getNotifications();
    }

    public Administrateur ajouterAdministrateur(Administrateur admin) {
    return admin;}
}
