import logging
import re

class ProfileAnalyzer:
    def __init__(self):
        self.logger = logging.getLogger(__name__)

    # -----------------------------------------------------------
    # PUBLIC METHOD
    # -----------------------------------------------------------
    def analyze(self, candidate_profile, offre_requirements=None):
        """Analyse complète d'un profil candidat"""
        try:
            self.logger.info("Début de l'analyse du profil...")

            analysis = {
                'soft_skills': self._analyze_soft_skills(candidate_profile),
                'technical_skills': self._analyze_technical_skills(candidate_profile),
                'experience_level': self._assess_experience_level(candidate_profile),
                'qualification_analysis': self._analyze_qualifications(candidate_profile, offre_requirements),
                'strengths': [],
                'improvement_areas': [],
                'overall_score': 0.0
            }

            # Score global + forces/faiblesses
            analysis['overall_score'] = self._calculate_overall_score(analysis)
            analysis['strengths'] = self._identify_profile_strengths(analysis)
            analysis['improvement_areas'] = self._identify_improvement_areas(analysis)

            self.logger.info("Analyse terminée avec succès.")
            return analysis

        except Exception as e:
            self.logger.error(f"Erreur dans l'analyse de profil: {str(e)}")
            return self._get_default_analysis()

    # -----------------------------------------------------------
    # INTERNAL ANALYSIS FUNCTIONS
    # -----------------------------------------------------------
    def _analyze_soft_skills(self, candidate_profile):
        """Analyse des soft skills basée sur profil."""

        prenom = candidate_profile.get('prenom', '').strip()

        # Sécurisation du score
        communication_score = min(1.0, 0.6 + len(prenom) * 0.01)

        return {
            'communication': communication_score,
            'teamwork': 0.8,
            'problem_solving': 0.75,
            'leadership': 0.6,
            'adaptability': 0.8,
            'creativity': 0.7
        }

    def _analyze_technical_skills(self, candidate_profile):
        """Analyse des compétences techniques"""
        skills = [s.lower().strip() for s in candidate_profile.get('competences', [])]
        skills_count = len(skills)

        return {
            'skills_list': skills,
            'diversity_score': min(1.0, skills_count / 10),
            'depth_score': 0.8 if skills_count >= 5 else 0.5,
            'specialization': self._assess_specialization(skills)
        }

    def _assess_experience_level(self, candidate_profile):
        """Évalue niveau d'expérience selon compétences / années."""
        years = candidate_profile.get('annees_experience')

        if years is not None:
            if years >= 8:
                return {'level': 'EXPERT', 'score': 0.9, 'years_equivalent': years}
            elif years >= 5:
                return {'level': 'SENIOR', 'score': 0.75, 'years_equivalent': years}
            elif years >= 2:
                return {'level': 'MID', 'score': 0.6, 'years_equivalent': years}
            else:
                return {'level': 'JUNIOR', 'score': 0.4, 'years_equivalent': years}

        # fallback → compétences seulement
        skills_count = len(candidate_profile.get('competences', []))

        if skills_count >= 8:
            level = 'EXPERT'; score = 0.85
        elif skills_count >= 5:
            level = 'SENIOR'; score = 0.7
        elif skills_count >= 3:
            level = 'MID'; score = 0.55
        else:
            level = 'JUNIOR'; score = 0.4

        return {
            'level': level,
            'score': score,
            'years_equivalent': skills_count * 1.2
        }

    def _analyze_qualifications(self, candidate_profile, offre_requirements):
        """Compare profil candidat vs exigences offre."""
        if not offre_requirements:
            return {'status': 'NO_OFFRE_DATA', 'recommendation': 'Données insuffisantes'}

        text = str(offre_requirements).lower()

        # Détection du niveau requis
        if "expert" in text or "senior" in text:
            required = 3
        elif "junior" in text:
            required = 1
        else:
            required = 2

        candidate_lvl = self._assess_experience_level(candidate_profile)
        mapping = {'JUNIOR': 1, 'MID': 2, 'SENIOR': 3, 'EXPERT': 4}

        diff = mapping.get(candidate_lvl["level"], 2) - required

        if diff >= 2:
            status = "HIGHLY_OVER_QUALIFIED"
        elif diff >= 1:
            status = "OVER_QUALIFIED"
        elif diff <= -2:
            status = "HIGHLY_UNDER_QUALIFIED"
        elif diff <= -1:
            status = "UNDER_QUALIFIED"
        else:
            status = "WELL_QUALIFIED"

        return {
            "status": status,
            "difference_score": diff,
            "recommendation": self._get_qualification_recommendation(status)
        }

    def _calculate_overall_score(self, analysis):
        """Score global pondéré"""
        weights = {
            'soft_skills': 0.3,
            'technical_skills': 0.4,
            'experience_level': 0.3
        }

        soft_skills_avg = sum(analysis['soft_skills'].values()) / len(analysis['soft_skills'])
        tech_score = analysis['technical_skills']['depth_score']
        exp_score = analysis['experience_level']['score']

        return round(
            soft_skills_avg * weights['soft_skills'] +
            tech_score * weights['technical_skills'] +
            exp_score * weights['experience_level'],
            3
        )

    def _assess_specialization(self, skills):
        """Détection robuste backend/front/full."""
        backend = {"java", "spring", "python", "node", "sql", "django"}
        frontend = {"javascript", "react", "angular", "vue", "css", "html"}

        backend_count = sum(1 for s in skills if any(b in s for b in backend))
        frontend_count = sum(1 for s in skills if any(f in s for f in frontend))

        if backend_count > frontend_count:
            return "BACKEND"
        elif frontend_count > backend_count:
            return "FRONTEND"
        else:
            return "FULLSTACK"

    def _identify_profile_strengths(self, analysis):
        strengths = []

        if analysis['technical_skills']['diversity_score'] > 0.7:
            strengths.append("Large éventail de compétences techniques")

        if analysis['experience_level']['score'] >= 0.75:
            strengths.append("Expérience solide et profil confirmé")

        if analysis['technical_skills']['specialization'] == "FULLSTACK":
            strengths.append("Polyvalence technique")

        if not strengths:
            strengths.append("Profil équilibré")

        return strengths

    def _identify_improvement_areas(self, analysis):
        areas = []

        if analysis['technical_skills']['diversity_score'] < 0.4:
            areas.append("Besoin de diversification technique")

        if analysis['soft_skills']['leadership'] < 0.6:
            areas.append("Évolution possible sur les compétences de leadership")

        if not areas:
            areas.append("Perfectionnement continu recommandé")

        return areas

    def _get_qualification_recommendation(self, status):
        recommendations = {
            'HIGHLY_OVER_QUALIFIED': "Candidat très surqualifié - attention au risque de démotivation.",
            'OVER_QUALIFIED': "Surqualifié - vérifier les motivations.",
            'WELL_QUALIFIED': "Très bon alignement avec l'offre.",
            'UNDER_QUALIFIED': "Sous-qualifié - prévoir un plan de montée en compétences.",
            'HIGHLY_UNDER_QUALIFIED': "Très sous-qualifié - profil peu adapté."
        }
        return recommendations.get(status, "Analyse supplémentaire recommandée")

    def _get_default_analysis(self):
        return {
            'soft_skills': {'communication': 0.5, 'teamwork': 0.5, 'problem_solving': 0.5},
            'technical_skills': {'skills_list': [], 'diversity_score': 0.5, 'depth_score': 0.5},
            'experience_level': {'level': 'MID', 'score': 0.5, 'years_equivalent': 2.0},
            'qualification_analysis': {'status': 'UNKNOWN', 'difference_score': 0},
            'strengths': ['Profil à analyser manuellement'],
            'improvement_areas': ['Données insuffisantes'],
            'overall_score': 0.5
        }
