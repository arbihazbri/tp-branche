import logging
import re
from datetime import datetime, timedelta
import numpy as np
from services.skill_extractor import SkillExtractor
from services.text_analyzer import TextAnalyzer

class FraudDetector:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.skill_extractor = SkillExtractor()
        self.text_analyzer = TextAnalyzer()

        # Patterns de détection de fraude
        self.suspicious_patterns = [
            r'\b(excellent|parfait|exceptionnel|remarquable)\b.{0,30}\b(toujours|jamais|tous|chaque)\b',
            r'\b(maîtrise|expert|avancé|supérieur)\b.{0,20}\b(\d+\s*(mois|semaines?))\b',
            r'\b(lead|manage|direct)\b.{0,50}\b(team|équipe|department)\b.*\b(étudiant|stage|intern)\b',
            r'\b(3|4|5)\s*ans?\b.{0,100}\b(senior|expert|lead)\b',
        ]

        self.exaggeration_indicators = [
            "meilleur de ma promotion",
            "expert en tout",
            "maîtrise parfaite",
            "exceptionnel dans",
            "toujours dépassé",
            "jamais eu de problème"
        ]

    def analyze(self, candidate_profile, application_data=None):
        """
        Analyse complète pour détection de fraude et incohérences
        """
        try:
            risk_score = 0.0
            red_flags = []
            confidence_factors = []

            # 1. Analyse des incohérences temporelles
            time_analysis = self._analyze_timeline_consistency(candidate_profile)
            risk_score += time_analysis['risk_contribution']
            red_flags.extend(time_analysis['red_flags'])
            confidence_factors.append(time_analysis['confidence'])

            # 2. Analyse d'exagération des compétences
            skill_analysis = self._analyze_skill_exaggeration(candidate_profile)
            risk_score += skill_analysis['risk_contribution']
            red_flags.extend(skill_analysis['red_flags'])
            confidence_factors.append(skill_analysis['confidence'])

            # 3. Analyse des patterns suspects
            pattern_analysis = self._analyze_suspicious_patterns(candidate_profile)
            risk_score += pattern_analysis['risk_contribution']
            red_flags.extend(pattern_analysis['red_flags'])
            confidence_factors.append(pattern_analysis['confidence'])

            # 4. Analyse de cohérence expérience/éducation
            experience_analysis = self._analyze_experience_consistency(candidate_profile)
            risk_score += experience_analysis['risk_contribution']
            red_flags.extend(experience_analysis['red_flags'])
            confidence_factors.append(experience_analysis['confidence'])

            # 5. Analyse des données d'application si disponibles
            if application_data:
                app_analysis = self._analyze_application_consistency(candidate_profile, application_data)
                risk_score += app_analysis['risk_contribution']
                red_flags.extend(app_analysis['red_flags'])
                confidence_factors.append(app_analysis['confidence'])

            # Normalisation du score de risque (0-1)
            normalized_risk = min(1.0, risk_score / 5.0)  # 5 analyses maximum

            # Calcul de la confiance moyenne
            avg_confidence = sum(confidence_factors) / len(confidence_factors) if confidence_factors else 0.8

            return {
                'risk_level': self._get_risk_level(normalized_risk),
                'risk_score': round(normalized_risk, 3),
                'red_flags': list(set(red_flags))[:10],  # Déduplication et limite
                'confidence': round(avg_confidence, 3),
                'recommendations': self._generate_fraud_recommendations(normalized_risk, red_flags),
                'detailed_analysis': {
                    'timeline_consistency': time_analysis,
                    'skill_exaggeration': skill_analysis,
                    'suspicious_patterns': pattern_analysis,
                    'experience_consistency': experience_analysis
                }
            }

        except Exception as e:
            self.logger.error(f"Erreur dans l'analyse de fraude: {str(e)}")
            return self._get_default_analysis()

    def _analyze_timeline_consistency(self, profile):
        """Analyse la cohérence des timelines expérience/éducation"""
        red_flags = []
        risk_contribution = 0.0

        # Simulation d'analyse de dates (à adapter avec vos données réelles)
        experiences = profile.get('experiences', [])
        educations = profile.get('formations', [])

        # Vérification chevauchement expériences
        if len(experiences) > 1:
            risk_contribution += 0.1
            # Ici, vous implémenteriez la logique de vérification des dates

        # Vérification âge/expérience incohérent
        age = profile.get('age')
        if age and experiences:
            exp_years = len(experiences) * 1.5  # Estimation
            if age < 25 and exp_years > 10:
                red_flags.append("Âge incohérent avec l'expérience déclarée")
                risk_contribution += 0.4

        return {
            'risk_contribution': risk_contribution,
            'red_flags': red_flags,
            'confidence': 0.7
        }

    def _analyze_skill_exaggeration(self, profile):
        """Détection d'exagération des compétences"""
        red_flags = []
        risk_contribution = 0.0

        skills = profile.get('competences', [])
        description = profile.get('description', '') + ' ' + profile.get('resume_text', '')

        if not description:
            return {'risk_contribution': 0.0, 'red_flags': [], 'confidence': 0.5}

        # Vérification nombre de compétences vs expérience
        if len(skills) > 15:
            red_flags.append("Nombre élevé de compétences pour l'expérience déclarée")
            risk_contribution += 0.2

        # Détection langage exagéré
        exaggeration_count = 0
        description_lower = description.lower()

        for indicator in self.exaggeration_indicators:
            if indicator in description_lower:
                exaggeration_count += 1

        if exaggeration_count >= 2:
            red_flags.append("Langage potentiellement exagéré dans la description")
            risk_contribution += 0.3

        # Vérification cohérence compétences/expérience
        senior_skills = ['architecture', 'lead', 'management', 'strategie']
        has_senior_skills = any(skill in description_lower for skill in senior_skills)
        experience_level = profile.get('niveau_experience', '').lower()

        if has_senior_skills and 'junior' in experience_level:
            red_flags.append("Compétences senior déclarées pour un profil junior")
            risk_contribution += 0.3

        return {
            'risk_contribution': risk_contribution,
            'red_flags': red_flags,
            'confidence': 0.8
        }

    def _analyze_suspicious_patterns(self, profile):
        """Recherche de patterns suspects dans le texte"""
        red_flags = []
        risk_contribution = 0.0

        text = self._get_profile_text(profile)
        if not text:
            return {'risk_contribution': 0.0, 'red_flags': [], 'confidence': 0.6}

        # Recherche de patterns regex
        pattern_matches = 0
        for pattern in self.suspicious_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                pattern_matches += 1

        if pattern_matches >= 2:
            red_flags.append("Patterns de langage suspects détectés")
            risk_contribution += 0.4

        # Vérification de la spécificité des descriptions
        vague_terms = ['divers', 'variés', 'multiple', 'différents']
        vague_count = sum(1 for term in vague_terms if term in text.lower())

        if vague_count > 3:
            red_flags.append("Descriptions trop vagues et non spécifiques")
            risk_contribution += 0.2

        return {
            'risk_contribution': risk_contribution,
            'red_flags': red_flags,
            'confidence': 0.75
        }

    def _analyze_experience_consistency(self, profile):
        """Vérification cohérence expérience/éducation"""
        red_flags = []
        risk_contribution = 0.0

        experiences = profile.get('experiences', [])
        educations = profile.get('formations', [])

        # Vérification progression de carrière
        if len(experiences) >= 3:
            # Logique de vérification de progression (simplifiée)
            titles = [exp.get('poste', '').lower() for exp in experiences]
            senior_terms = ['senior', 'lead', 'manager', 'director', 'head']
            junior_terms = ['junior', 'assistant', 'stagiaire', 'apprenti']

            senior_positions = sum(1 for title in titles if any(term in title for term in senior_terms))
            junior_positions = sum(1 for title in titles if any(term in title for term in junior_terms))

            if senior_positions > 0 and junior_positions > 0:
                # Progression normale
                pass
            elif senior_positions == len(titles) and len(titles) > 2:
                red_flags.append("Progression de carrière potentiellement anormale")
                risk_contribution += 0.2

        return {
            'risk_contribution': risk_contribution,
            'red_flags': red_flags,
            'confidence': 0.7
        }

    def _analyze_application_consistency(self, profile, application_data):
        """Analyse cohérence avec les données de candidature"""
        red_flags = []
        risk_contribution = 0.0

        # Vérification incohérences entre profil et candidature
        profile_skills = set(profile.get('competences', []))
        application_skills = set(application_data.get('competences_mises_en_avant', []))

        if application_skills and not profile_skills.issuperset(application_skills):
            red_flags.append("Incohérence entre compétences profil et candidature")
            risk_contribution += 0.3

        return {
            'risk_contribution': risk_contribution,
            'red_flags': red_flags,
            'confidence': 0.8
        }

    def _get_profile_text(self, profile):
        """Extrait tout le texte du profil pour analyse"""
        text_parts = [
            profile.get('description', ''),
            profile.get('resume_text', ''),
            ' '.join(profile.get('competences', [])),
            ' '.join([exp.get('description', '') for exp in profile.get('experiences', [])]),
            ' '.join([edu.get('description', '') for edu in profile.get('formations', [])])
        ]
        return ' '.join(text_parts).lower()

    def _get_risk_level(self, risk_score):
        """Détermine le niveau de risque"""
        if risk_score >= 0.7:
            return "HIGH"
        elif risk_score >= 0.4:
            return "MEDIUM"
        elif risk_score >= 0.2:
            return "LOW"
        else:
            return "VERY_LOW"

    def _generate_fraud_recommendations(self, risk_score, red_flags):
        """Génère des recommandations basées sur l'analyse"""
        recommendations = []

        if risk_score >= 0.7:
            recommendations.extend([
                "🔴 Vérification approfondie recommandée",
                "📞 Contact direct pour validation des informations",
                "📋 Vérification des références obligatoire"
            ])
        elif risk_score >= 0.4:
            recommendations.extend([
                "🟠 Vérification supplémentaire conseillée",
                "❓ Poser des questions spécifiques lors de l'entretien",
                "📊 Vérifier la cohérence des expériences"
            ])
        elif risk_score >= 0.2:
            recommendations.extend([
                "🟡 Surveillance standard recommandée",
                "📝 Noter les points à clarifier"
            ])
        else:
            recommendations.append("🟢 Profil apparemment fiable - Procédure standard")

        if red_flags:
            recommendations.append(f"🚩 {len(red_flags)} drapeaux rouges identifiés")

        return recommendations

    def _get_default_analysis(self):
        """Retourne une analyse par défaut en cas d'erreur"""
        return {
            'risk_level': 'UNKNOWN',
            'risk_score': 0.5,
            'red_flags': ['Analyse indisponible - vérification manuelle recommandée'],
            'confidence': 0.5,
            'recommendations': ['Vérification manuelle nécessaire'],
            'detailed_analysis': {}
        }