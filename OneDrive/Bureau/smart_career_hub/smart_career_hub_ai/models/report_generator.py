import logging
from datetime import datetime
import json

class ReportGenerator:
    def __init__(self):
        self.logger = logging.getLogger(__name__)

    def generate_comprehensive_report(self, candidate_profile, offre, match_data):
        """
        Génère un rapport IA complet pour le recruteur
        """
        try:
            report = {
                'metadata': {
                    'report_id': f"RAPPORT_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                    'generated_at': datetime.now().isoformat(),
                    'candidate_id': candidate_profile.get('id'),
                    'offre_id': offre.get('id'),
                    'report_type': 'COMPREHENSIVE_ANALYSIS'
                },
                'executive_summary': self._generate_executive_summary(candidate_profile, offre, match_data),
                'technical_analysis': self._generate_technical_analysis(candidate_profile, offre),
                'cultural_fit': self._assess_cultural_fit(candidate_profile, offre),
                'risk_assessment': self._assess_risks(candidate_profile),
                'interview_recommendations': self._generate_interview_questions(candidate_profile, offre),
                'comparative_analysis': self._compare_with_ideal_profile(candidate_profile, offre),
                'actionable_insights': self._generate_actionable_insights(candidate_profile, offre, match_data),
                'scoring_breakdown': self._generate_scoring_breakdown(match_data)
            }

            return report

        except Exception as e:
            self.logger.error(f"Erreur génération rapport: {str(e)}")
            return self._get_default_report(candidate_profile, offre)

    def _generate_executive_summary(self, candidate, offre, match_data):
        """Résumé exécutif pour prise de décision rapide"""
        match_score = match_data.get('match_score', 0)
        overall_score = match_data.get('overall_score', 0)

        return {
            'overall_assessment': self._get_overall_assessment(overall_score),
            'key_strengths': self._extract_key_strengths(candidate, offre),
            'main_concerns': self._identify_main_concerns(candidate, offre),
            'recommendation': self._get_executive_recommendation(overall_score),
            'urgency_level': self._assess_urgency(candidate, offre),
            'summary_score': round(overall_score, 2)
        }

    def _generate_technical_analysis(self, candidate, offre):
        """Analyse technique détaillée"""
        candidate_skills = candidate.get('competences', [])
        offre_requirements = self._extract_requirements_from_offre(offre)

        return {
            'skills_match': {
                'matching_skills': self._find_matching_skills(candidate_skills, offre_requirements),
                'missing_skills': self._find_missing_skills(candidate_skills, offre_requirements),
                'additional_skills': self._find_additional_skills(candidate_skills, offre_requirements),
                'match_percentage': self._calculate_skills_match_percentage(candidate_skills, offre_requirements)
            },
            'experience_evaluation': {
                'level': self._assess_experience_level(candidate),
                'relevance': self._assess_experience_relevance(candidate, offre),
                'progression': self._analyze_career_progression(candidate)
            },
            'technical_gaps': self._identify_technical_gaps(candidate, offre)
        }

    def _assess_cultural_fit(self, candidate, offre):
        """Évaluation de la compatibilité culturelle"""
        return {
            'work_style_compatibility': self._assess_work_style(candidate, offre),
            'values_alignment': self._assess_values_alignment(candidate, offre),
            'team_fit': self._assess_team_fit(candidate, offre),
            'adaptability_score': self._assess_adaptability(candidate),
            'cultural_risks': self._identify_cultural_risks(candidate, offre)
        }

    def _assess_risks(self, candidate):
        """Évaluation des risques"""
        return {
            'retention_risk': self._assess_retention_risk(candidate),
            'performance_risk': self._assess_performance_risk(candidate),
            'adaptation_risk': self._assess_adaptation_risk(candidate),
            'cultural_risk': self._assess_cultural_risk(candidate),
            'overall_risk_level': self._calculate_overall_risk(candidate)
        }

    def _generate_interview_questions(self, candidate, offre):
        """Génération de questions d'entretien personnalisées"""
        technical_questions = self._generate_technical_questions(candidate, offre)
        behavioral_questions = self._generate_behavioral_questions(candidate, offre)
        cultural_questions = self._generate_cultural_questions(candidate, offre)

        return {
            'technical_questions': technical_questions,
            'behavioral_questions': behavioral_questions,
            'cultural_questions': cultural_questions,
            'red_flag_questions': self._generate_red_flag_questions(candidate),
            'strength_based_questions': self._generate_strength_questions(candidate, offre)
        }

    def _compare_with_ideal_profile(self, candidate, offre):
        """Comparaison avec le profil idéal pour le poste"""
        return {
            'gap_analysis': self._perform_gap_analysis(candidate, offre),
            'potential_assessment': self._assess_potential(candidate, offre),
            'training_needs': self._identify_training_needs(candidate, offre),
            'time_to_productivity': self._estimate_time_to_productivity(candidate, offre)
        }

    def _generate_actionable_insights(self, candidate, offre, match_data):
        """Insights actionnables pour le recruteur"""
        insights = []

        # Insight sur le matching
        match_score = match_data.get('match_score', 0)
        if match_score >= 0.8:
            insights.append("🎯 Candidat très aligné - Priorité haute")
        elif match_score >= 0.6:
            insights.append("✅ Bon alignement - À programmer rapidement")
        else:
            insights.append("⚠️ Alignement modéré - Nécessite évaluation approfondie")

        # Insight sur les compétences
        candidate_skills = candidate.get('competences', [])
        if len(candidate_skills) > 10:
            insights.append("🛠️ Large éventail de compétences - Polyvalent")

        # Insight sur l'expérience
        experiences = candidate.get('experiences', [])
        if len(experiences) >= 3:
            insights.append("📈 Expérience solide - Courbe d'apprentissage rapide")

        return insights

    def _generate_scoring_breakdown(self, match_data):
        """Détail du scoring pour transparence"""
        return {
            'technical_skills_score': match_data.get('technical_score', 0),
            'experience_score': match_data.get('experience_score', 0),
            'cultural_fit_score': match_data.get('cultural_score', 0),
            'potential_score': match_data.get('potential_score', 0),
            'overall_score': match_data.get('overall_score', 0),
            'weighting_explanation': "Scores calculés basés sur l'alignement avec les exigences du poste"
        }

    # Méthodes helper (implémentations simplifiées)
    def _get_overall_assessment(self, score):
        assessments = {
            0.9: "Exceptionnel - Correspondance parfaite",
            0.8: "Excellent - Très bon fit",
            0.7: "Bon - Solide candidat",
            0.6: "Correct - À considérer",
            0.5: "Moyen - Évaluation approfondie nécessaire",
            0.4: "Faible - Non recommandé"
        }
        return assessments.get(round(score, 1), "À évaluer manuellement")

    def _extract_key_strengths(self, candidate, offre):
        # Implémentation simplifiée
        strengths = []
        candidate_skills = candidate.get('competences', [])
        offre_text = (offre.get('titre', '') + ' ' + offre.get('description', '')).lower()

        for skill in candidate_skills:
            if skill.lower() in offre_text:
                strengths.append(f"Compétence {skill} très recherchée")

        return strengths[:3] if strengths else ["Profil adaptable", "Potentiel de croissance"]

    def _identify_main_concerns(self, candidate, offre):
        return ["Vérification expérience spécifique", "Adaptation équipe à confirmer"]

    def _get_executive_recommendation(self, score):
        if score >= 0.8:
            return "🌟 RECOMMANDÉ - Programmer entretien urgent"
        elif score >= 0.6:
            return "✅ FAVORABLE - Programmer entretien sous 7 jours"
        elif score >= 0.4:
            return "⚠️ RÉSERVÉ - Évaluer autres candidats d'abord"
        else:
            return "❌ NON RECOMMANDÉ - Explorer autres profils"

    def _assess_urgency(self, candidate, offre):
        return "ÉLEVÉE"  # À adapter avec logique métier

    def _extract_requirements_from_offre(self, offre):
        # Extraction simplifiée des requirements
        text = (offre.get('titre', '') + ' ' + offre.get('description', '')).lower()
        skills = ['java', 'spring', 'python', 'javascript', 'sql', 'docker', 'react', 'angular']
        return [skill for skill in skills if skill in text]

    def _find_matching_skills(self, candidate_skills, required_skills):
        return list(set(candidate_skills) & set(required_skills))

    def _find_missing_skills(self, candidate_skills, required_skills):
        return list(set(required_skills) - set(candidate_skills))

    def _find_additional_skills(self, candidate_skills, required_skills):
        return list(set(candidate_skills) - set(required_skills))

    def _calculate_skills_match_percentage(self, candidate_skills, required_skills):
        if not required_skills:
            return 0.0
        matching = len(set(candidate_skills) & set(required_skills))
        return round(matching / len(required_skills), 2)

    def _assess_experience_level(self, candidate):
        experiences = candidate.get('experiences', [])
        if len(experiences) >= 5:
            return "SENIOR"
        elif len(experiences) >= 3:
            return "MID"
        else:
            return "JUNIOR"

    def _assess_experience_relevance(self, candidate, offre):
        return "ÉLEVÉE"  # À adapter

    def _analyze_career_progression(self, candidate):
        return "PROGRESSION NORMALE"  # À adapter

    def _identify_technical_gaps(self, candidate, offre):
        return ["Formation complémentaire possible"]  # À adapter

    def _assess_work_style(self, candidate, offre):
        return "COMPATIBLE"  # À adapter

    def _assess_values_alignment(self, candidate, offre):
        return "ALIGNÉ"  # À adapter

    def _assess_team_fit(self, candidate, offre):
        return "BON FIT"  # À adapter

    def _assess_adaptability(self, candidate):
        return 0.7  # À adapter

    def _identify_cultural_risks(self, candidate, offre):
        return []  # À adapter

    def _assess_retention_risk(self, candidate):
        return "FAIBLE"  # À adapter

    def _assess_performance_risk(self, candidate):
        return "MOYEN"  # À adapter

    def _assess_adaptation_risk(self, candidate):
        return "FAIBLE"  # À adapter

    def _assess_cultural_risk(self, candidate):
        return "FAIBLE"  # À adapter

    def _calculate_overall_risk(self, candidate):
        return "FAIBLE"  # À adapter

    def _generate_technical_questions(self, candidate, offre):
        return [
            "Pouvez-vous décrire votre expérience avec Java Spring Boot?",
            "Comment gérez-vous les performances des applications?",
            "Quelle est votre approche pour les tests unitaires?"
        ]

    def _generate_behavioral_questions(self, candidate, offre):
        return [
            "Comment gérez-vous les délais serrés?",
            "Pouvez-vous donner un exemple de résolution de problème complexe?",
            "Comment travaillez-vous en équipe?"
        ]

    def _generate_cultural_questions(self, candidate, offre):
        return [
            "Qu'est-ce qui vous motive dans votre travail?",
            "Comment vous adaptez-vous aux changements?",
            "Quelle est votre philosophie de travail?"
        ]

    def _generate_red_flag_questions(self, candidate):
        return [
            "Pouvez-vous expliquer cette période entre deux emplois?",
            "Comment justifiez-vous cette évolution de carrière?"
        ]

    def _generate_strength_questions(self, candidate, offre):
        return [
            "Pouvez-vous développer sur votre expérience en architecture?",
            "Comment avez-vous géré ce projet complexe?"
        ]

    def _perform_gap_analysis(self, candidate, offre):
        return {
            'major_gaps': [],
            'minor_gaps': ["Formation spécifique à prévoir"],
            'development_areas': ["Leadership technique"]
        }

    def _assess_potential(self, candidate, offre):
        return "ÉLEVÉ"  # À adapter

    def _identify_training_needs(self, candidate, offre):
        return ["Formation architecture cloud", "Développement leadership"]

    def _estimate_time_to_productivity(self, candidate, offre):
        return "3-6 mois"  # À adapter

    def _get_default_report(self, candidate, offre):
        """Rapport par défaut en cas d'erreur"""
        return {
            'metadata': {
                'report_id': 'DEFAULT',
                'generated_at': datetime.now().isoformat(),
                'candidate_id': candidate.get('id'),
                'offre_id': offre.get('id'),
                'report_type': 'DEFAULT'
            },
            'executive_summary': {
                'overall_assessment': 'Analyse indisponible',
                'key_strengths': ['Vérification manuelle requise'],
                'main_concerns': ['Données insuffisantes'],
                'recommendation': 'Évaluer manuellement',
                'urgency_level': 'STANDARD',
                'summary_score': 0.5
            },
            'error': 'Rapport complet indisponible - vérification manuelle recommandée'
        }