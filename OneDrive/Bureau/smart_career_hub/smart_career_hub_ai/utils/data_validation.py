import re
import logging
from datetime import datetime
import json

class DataValidator:
    def __init__(self):
        self.logger = logging.getLogger(__name__)

    def validate_candidate_data(self, candidate_data):
        """Valide les données d'un candidat"""
        errors = []
        warnings = []

        # Validation des champs obligatoires (email devient optionnel pour assouplir l'API)
        required_fields = ['nom', 'prenom']
        for field in required_fields:
            if not candidate_data.get(field):
                errors.append(f"Champ obligatoire manquant: {field}")

        # Validation de l'email (facultatif)
        email = candidate_data.get('email', '')
        if email and not self._is_valid_email(email):
            errors.append("Format d'email invalide")

        # Validation des compétences
        competences = candidate_data.get('competences', [])
        if not competences:
            warnings.append("Aucune compétence spécifiée")
        elif len(competences) > 20:
            warnings.append("Nombre élevé de compétences - vérification recommandée")

        # Validation de l'expérience
        experiences = candidate_data.get('experiences', [])
        if experiences:
            experience_validation = self._validate_experiences(experiences)
            errors.extend(experience_validation['errors'])
            warnings.extend(experience_validation['warnings'])

        # Validation des formations
        formations = candidate_data.get('formations', [])
        if formations:
            education_validation = self._validate_educations(formations)
            errors.extend(education_validation['errors'])
            warnings.extend(education_validation['warnings'])

        return {
            'is_valid': len(errors) == 0,
            'errors': errors,
            'warnings': warnings,
            'score': self._calculate_validation_score(errors, warnings)
        }

    def validate_offre_data(self, offre_data):
        """Valide les données d'une offre d'emploi"""
        errors = []
        warnings = []

        # Validation des champs obligatoires
        required_fields = ['titre', 'description']
        for field in required_fields:
            if not offre_data.get(field):
                errors.append(f"Champ obligatoire manquant: {field}")

        # Validation du titre
        titre = offre_data.get('titre', '')
        if len(titre) < 5:
            warnings.append("Titre d'offre très court")
        elif len(titre) > 100:
            warnings.append("Titre d'offre très long")

        # Validation de la description
        description = offre_data.get('description', '')
        if len(description) < 50:
            warnings.append("Description d'offre très courte")
        elif len(description) > 5000:
            warnings.append("Description d'offre très longue")

        # Validation du statut
        statut = offre_data.get('statut', '')
        valid_statuts = ['OUVERTE', 'FERMEE', 'SUSPENDUE', 'BROUILLON']
        if statut and statut not in valid_statuts:
            warnings.append(f"Statut d'offre non standard: {statut}")

        return {
            'is_valid': len(errors) == 0,
            'errors': errors,
            'warnings': warnings,
            'score': self._calculate_validation_score(errors, warnings)
        }

    def validate_ai_request(self, request_data, endpoint_type):
        """Valide les données de requête pour les endpoints IA"""
        errors = []

        if not request_data:
            errors.append("Données de requête manquantes")
            return {'is_valid': False, 'errors': errors}

        # Validation selon le type d'endpoint
        if endpoint_type == 'match-candidates':
            if 'offre' not in request_data:
                errors.append("Donnée 'offre' manquante")
            if 'candidates' not in request_data:
                errors.append("Donnée 'candidates' manquante")
            elif not isinstance(request_data['candidates'], list):
                errors.append("'candidates' doit être une liste")

        elif endpoint_type == 'analyze-profile':
            if 'candidate_profile' not in request_data:
                errors.append("Donnée 'candidate_profile' manquante")

        elif endpoint_type == 'detect-fraud':
            if 'candidate_profile' not in request_data:
                errors.append("Donnée 'candidate_profile' manquante")

        elif endpoint_type == 'generate-report':
            if 'candidate_profile' not in request_data:
                errors.append("Donnée 'candidate_profile' manquante")
            if 'offre' not in request_data:
                errors.append("Donnée 'offre' manquante")

        # Validation de la taille des données
        if self._is_data_too_large(request_data):
            errors.append("Taille des données trop importante")

        return {
            'is_valid': len(errors) == 0,
            'errors': errors
        }

    def _is_valid_email(self, email):
        """Valide le format d'email"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None

    def _validate_experiences(self, experiences):
        """Valide les données d'expérience"""
        errors = []
        warnings = []

        for i, exp in enumerate(experiences):
            # Validation des dates
            date_debut = exp.get('date_debut')
            date_fin = exp.get('date_fin')

            if date_debut and date_fin:
                try:
                    debut = datetime.fromisoformat(date_debut.replace('Z', '+00:00'))
                    fin = datetime.fromisoformat(date_fin.replace('Z', '+00:00'))

                    if debut > fin:
                        errors.append(f"Expérience {i+1}: date de début après date de fin")
                    if fin > datetime.now():
                        warnings.append(f"Expérience {i+1}: date de fin dans le futur")

                except ValueError:
                    errors.append(f"Expérience {i+1}: format de date invalide")

            # Validation du poste
            poste = exp.get('poste', '')
            if not poste:
                warnings.append(f"Expérience {i+1}: poste non spécifié")
            elif len(poste) > 100:
                warnings.append(f"Expérience {i+1}: nom de poste très long")

            # Validation de l'entreprise
            entreprise = exp.get('entreprise', '')
            if not entreprise:
                warnings.append(f"Expérience {i+1}: entreprise non spécifiée")

        return {'errors': errors, 'warnings': warnings}

    def _validate_educations(self, formations):
        """Valide les données de formation"""
        errors = []
        warnings = []

        for i, formation in enumerate(formations):
            # Validation de l'établissement
            etablissement = formation.get('etablissement', '')
            if not etablissement:
                warnings.append(f"Formation {i+1}: établissement non spécifié")

            # Validation du diplôme
            diplome = formation.get('diplome', '')
            if not diplome:
                warnings.append(f"Formation {i+1}: diplôme non spécifié")

            # Validation des dates
            annee_obtention = formation.get('annee_obtention')
            if annee_obtention:
                try:
                    annee = int(annee_obtention)
                    current_year = datetime.now().year
                    if annee < 1950 or annee > current_year:
                        warnings.append(f"Formation {i+1}: année d'obtention suspecte")
                except ValueError:
                    errors.append(f"Formation {i+1}: année d'obtention invalide")

        return {'errors': errors, 'warnings': warnings}

    def _is_data_too_large(self, data):
        """Vérifie si les données sont trop volumineuses"""
        try:
            data_size = len(json.dumps(data))
            return data_size > 10 * 1024 * 1024  # 10MB limit
        except:
            return False

    def _calculate_validation_score(self, errors, warnings):
        """Calcule un score de validation (0-1)"""
        if errors:
            return 0.0

        base_score = 1.0
        warning_penalty = len(warnings) * 0.1

        return max(0.0, base_score - warning_penalty)

    def sanitize_text(self, text):
        """Nettoie et sécurise le texte"""
        if not text:
            return ""

        # Suppression des balises HTML
        text = re.sub(r'<[^>]+>', '', text)

        # Échappement des caractères spéciaux
        text = text.replace('\\', '\\\\').replace('"', '\\"').replace("'", "\\'")

        # Limitation de la longueur
        if len(text) > 10000:
            text = text[:10000] + "..."

        return text

    def validate_api_key(self, api_key):
        """Valide une clé API (simplifiée)"""
        if not api_key:
            return False

        # En production, vous utiliseriez une vraie validation
        # Pour le développement, on accepte n'importe quelle clé non vide
        return len(api_key.strip()) > 0