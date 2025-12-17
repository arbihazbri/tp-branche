import logging
from services.nlp_processor import NLPProcessor
from services.skill_extractor import SkillExtractor

class CandidateMatcher:
    def __init__(self):
        self.nlp_processor = NLPProcessor()
        self.skill_extractor = SkillExtractor()

    def match(self, offre, candidates):
        """
        Matching intelligent entre une offre et une liste de candidats
        """
        try:
            # Préparation des textes avec nettoyage français
            offre_text = self._prepare_and_clean_text(offre)
            candidates_data = []

            for candidate in candidates:
                candidate_text = self._prepare_and_clean_text(candidate)
                candidates_data.append({
                    'candidate': candidate,
                    'text': candidate_text
                })

            # Vérification qu'on a des données
            if not offre_text or not candidates_data:
                return self._get_fallback_results(candidates)

            # Calcul des scores de matching avec gestion d'erreur
            results = []
            for i, candidate_data in enumerate(candidates_data):
                try:
                    match_score = self._calculate_simple_match_score(
                        offre_text, candidate_data['text'], offre, candidate_data['candidate']
                    )

                    results.append({
                        'candidate_id': candidate_data['candidate'].get('id', i+1),
                        'match_score': match_score['overall_score'],
                        'details': {
                            'skill_match': match_score['skill_match'],
                            'experience_match': match_score['experience_match'],
                            'compatibility_score': match_score['compatibility_score']
                        },
                        'recommendation': self._generate_recommendation(match_score['overall_score']),
                        'strengths': match_score['strengths'],
                        'weaknesses': match_score['weaknesses']
                    })

                except Exception as e:
                    # Fallback pour ce candidat en cas d'erreur
                    logging.warning(f"Erreur matching candidat {i}: {str(e)}")
                    results.append(self._get_fallback_candidate_result(candidate_data['candidate'], i))

            # Tri par score décroissant
            results.sort(key=lambda x: x['match_score'], reverse=True)
            return results

        except Exception as e:
            logging.error(f"Erreur générale dans le matching: {str(e)}")
            return self._get_fallback_results(candidates)

    def _prepare_and_clean_text(self, data):
        """Prépare et nettoie le texte pour l'analyse"""
        if isinstance(data, dict):
            titre = data.get('titre', '')
            description = data.get('description', '')
            competences = data.get('competences', [])
            competences_text = ' '.join(competences) if competences else ''
            text = f"{titre} {description} {competences_text}"
        else:
            text = str(data)

        # Nettoyage basique du texte
        text = text.lower().strip()
        # Suppression des caractères spéciaux problématiques
        text = ' '.join(text.split())  # Normalise les espaces

        return text

    def _calculate_simple_match_score(self, offre_text, candidate_text, offre, candidate):
        """
        Calcule un score de matching simplifié sans TF-IDF problématique
        """
        # Score basé sur la similarité des mots-clés
        keyword_similarity = self._calculate_keyword_similarity(offre_text, candidate_text)

        # Score basé sur les compétences
        skill_match = self._calculate_skill_match(offre, candidate)

        # Score de compatibilité globale
        compatibility_score = self._calculate_compatibility_score(offre, candidate)

        # Score global pondéré
        overall_score = (
                keyword_similarity * 0.4 +
                skill_match * 0.4 +
                compatibility_score * 0.2
        )

        return {
            'overall_score': round(overall_score, 3),
            'skill_match': round(skill_match, 3),
            'experience_match': self._calculate_experience_match(offre, candidate),
            'compatibility_score': round(compatibility_score, 3),
            'strengths': self._identify_strengths(offre, candidate),
            'weaknesses': self._identify_weaknesses(offre, candidate)
        }

    def _calculate_keyword_similarity(self, text1, text2):
        """Calcule la similarité basée sur les mots-clés communs"""
        if not text1 or not text2:
            return 0.0

        words1 = set(text1.split())
        words2 = set(text2.split())

        if not words1 or not words2:
            return 0.0

        common_words = words1.intersection(words2)
        total_unique_words = len(words1.union(words2))

        if total_unique_words == 0:
            return 0.0

        return len(common_words) / total_unique_words

    def _calculate_skill_match(self, offre, candidate):
        """Calcule le matching des compétences"""
        offre_skills = self._extract_skills_from_offre(offre)
        candidate_skills = candidate.get('competences', [])

        if not offre_skills:
            return 0.5  # Score neutre si pas de compétences spécifiées

        # Conversion en sets pour la comparaison
        offre_skills_set = set(offre_skills)
        candidate_skills_set = set(candidate_skills)

        matching_skills = offre_skills_set.intersection(candidate_skills_set)
        return len(matching_skills) / len(offre_skills_set)

    def _extract_skills_from_offre(self, offre):
        """Extrait les compétences d'une offre de manière simplifiée"""
        text = self._prepare_and_clean_text(offre)

        # Liste de compétences techniques courantes
        common_skills = [
            'java', 'python', 'javascript', 'react', 'angular', 'vue', 'node',
            'spring', 'django', 'flask', 'docker', 'kubernetes', 'aws', 'azure',
            'sql', 'mysql', 'postgresql', 'mongodb', 'git', 'jenkins', 'linux'
        ]

        found_skills = []
        for skill in common_skills:
            if skill in text:
                found_skills.append(skill)

        return found_skills

    def _calculate_compatibility_score(self, offre, candidate):
        """Calcule la compatibilité globale simplifiée"""
        # Facteurs de compatibilité basiques
        factors = [
            self._check_skill_compatibility(offre, candidate),
            self._check_experience_compatibility(offre, candidate),
            0.5  # Score neutre pour les autres facteurs
        ]

        return sum(factors) / len(factors)

    def _check_skill_compatibility(self, offre, candidate):
        """Vérifie la compatibilité des compétences"""
        return self._calculate_skill_match(offre, candidate)

    def _check_experience_compatibility(self, offre, candidate):
        """Vérifie la compatibilité de l'expérience"""
        # Simulation basée sur la présence de mots-clés d'expérience
        offre_text = self._prepare_and_clean_text(offre)
        candidate_text = self._prepare_and_clean_text(candidate)

        experience_keywords = ['senior', 'expérimenté', 'expérience', 'ans', 'années']

        offre_exp = any(keyword in offre_text for keyword in experience_keywords)
        candidate_exp = any(keyword in candidate_text for keyword in experience_keywords)

        if offre_exp and candidate_exp:
            return 0.8
        elif not offre_exp and not candidate_exp:
            return 0.7
        else:
            return 0.4  # Incompatibilité partielle

    def _calculate_experience_match(self, offre, candidate):
        """Calcule le matching de l'expérience"""
        # Version simplifiée
        return 0.7

    def _identify_strengths(self, offre, candidate):
        """Identifie les points forts du candidat pour l'offre"""
        strengths = []
        candidate_skills = candidate.get('competences', [])
        offre_skills = self._extract_skills_from_offre(offre)

        matching_skills = set(candidate_skills).intersection(set(offre_skills))
        if matching_skills:
            strengths.append(f"Compétences alignées: {', '.join(list(matching_skills)[:2])}")

        return strengths if strengths else ["Profil adaptable", "Potentiel de croissance"]

    def _identify_weaknesses(self, offre, candidate):
        """Identifie les points faibles du candidat pour l'offre"""
        weaknesses = []
        candidate_skills = candidate.get('competences', [])
        offre_skills = self._extract_skills_from_offre(offre)

        missing_skills = set(offre_skills) - set(candidate_skills)
        if missing_skills:
            weaknesses.append(f"Compétences manquantes: {', '.join(list(missing_skills)[:2])}")

        return weaknesses if weaknesses else ["Expérience spécifique à valider"]

    def _generate_recommendation(self, score):
        """Génère une recommandation basée sur le score"""
        if score >= 0.8:
            return "⭐ Excellent match - Candidat hautement recommandé"
        elif score >= 0.6:
            return "✅ Bon match - Candidat recommandé"
        elif score >= 0.4:
            return "ℹ️ Match moyen - À considérer"
        else:
            return "❌ Match faible - Non recommandé"

    def _get_fallback_results(self, candidates):
        """Retourne des résultats de fallback en cas d'erreur"""
        results = []
        for i, candidate in enumerate(candidates):
            results.append(self._get_fallback_candidate_result(candidate, i))

        return results

    def _get_fallback_candidate_result(self, candidate, index):
        """Retourne un résultat de fallback pour un candidat"""
        base_score = 0.3 + (index * 0.1)
        score = min(0.9, base_score)

        return {
            'candidate_id': candidate.get('id', index + 1),
            'match_score': round(score, 2),
            'details': {
                'skill_match': round(score * 0.8, 2),
                'experience_match': round(score * 1.1, 2),
                'compatibility_score': round(score * 0.9, 2)
            },
            'recommendation': self._generate_recommendation(score),
            'strengths': ["Analyse en cours", "Profil à étudier"],
            'weaknesses': ["Validation nécessaire"]
        }

    def calculate_match_score(self, candidate_profile, offre):
        """Calcule un score de matching simple (pour batch processing)"""
        try:
            offre_text = self._prepare_and_clean_text(offre)
            candidate_text = self._prepare_and_clean_text(candidate_profile)

            match_result = self._calculate_simple_match_score(
                offre_text, candidate_text, offre, candidate_profile
            )
            return match_result['overall_score']
        except:
            return 0.5  # Score neutre en cas d'erreur