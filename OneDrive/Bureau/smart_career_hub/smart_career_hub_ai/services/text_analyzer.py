import re
import logging
from collections import Counter

class TextAnalyzer:
    def __init__(self):
        self.logger = logging.getLogger(__name__)

    def analyze_complexity(self, text):
        """Analyse la complexité d'un texte"""
        if not text:
            return {'complexity_level': 'unknown', 'score': 0.0}

        words = text.split()
        sentences = [s for s in re.split(r'[.!?]+', text) if s.strip()]

        if len(words) == 0 or len(sentences) == 0:
            return {'complexity_level': 'unknown', 'score': 0.0}

        # Métriques de complexité
        avg_sentence_length = len(words) / len(sentences)
        avg_word_length = sum(len(word) for word in words) / len(words)

        # Compte des mots complexes (longs mots techniques)
        complex_words = [word for word in words if len(word) > 8]
        complex_word_ratio = len(complex_words) / len(words)

        # Score de complexité composite
        complexity_score = (
                min(avg_sentence_length / 20, 1.0) * 0.4 +
                min(avg_word_length / 10, 1.0) * 0.3 +
                min(complex_word_ratio * 10, 1.0) * 0.3
        )

        # Niveau de complexité
        if complexity_score >= 0.7:
            level = 'high'
        elif complexity_score >= 0.4:
            level = 'medium'
        else:
            level = 'low'

        return {
            'complexity_level': level,
            'score': round(complexity_score, 3),
            'metrics': {
                'avg_sentence_length': round(avg_sentence_length, 1),
                'avg_word_length': round(avg_word_length, 1),
                'complex_word_ratio': round(complex_word_ratio, 3),
                'word_count': len(words),
                'sentence_count': len(sentences)
            }
        }

    def detect_exaggeration(self, text):
        """Détecte l'exagération dans le texte"""
        if not text:
            return {'exaggeration_level': 'low', 'score': 0.0}

        exaggeration_indicators = [
            # Superlatifs
            r'\b(le\s+plus|meilleur|pire|unique|exceptionnel|parfait|idéal)\b',
            # Absolus
            r'\b(toujours|jamais|tous|aucun|rien|tout)\b',
            # Exagérations quantitatives
            r'\b(des\s+centaines|des\s+milliers|énormément|immense|colossal)\b',
            # Revendications excessives
            r'\b(expert|maître|gourou|spécialiste|autorité)\b.*\b(dans|en|du)\b'
        ]

        matches_count = 0
        total_indicators = len(exaggeration_indicators)

        for pattern in exaggeration_indicators:
            if re.search(pattern, text, re.IGNORECASE):
                matches_count += 1

        exaggeration_score = matches_count / total_indicators

        # Niveau d'exagération
        if exaggeration_score >= 0.6:
            level = 'high'
        elif exaggeration_score >= 0.3:
            level = 'medium'
        else:
            level = 'low'

        return {
            'exaggeration_level': level,
            'score': round(exaggeration_score, 3),
            'matches_found': matches_count,
            'total_indicators': total_indicators
        }

    def analyze_specificity(self, text):
        """Analyse la spécificité et le niveau de détail"""
        if not text:
            return {'specificity_level': 'low', 'score': 0.0}

        # Indicateurs de haute spécificité
        high_specificity_indicators = [
            # Chiffres et métriques
            r'\b(\d+%\s|\d+\s*(ans?|mois)|%\s*(d\'|de)\s*(augmentation|amélioration|réduction))\b',
            # Technologies spécifiques
            r'\b(java\s*8|python\s*3\.\d+|react\s*\d+|angular\s*\d+)\b',
            # Méthodologies précises
            r'\b(scrum|agile|kanban|devops|ci/cd)\b',
            # Résultats quantifiables
            r'\b(augmenté|réduit|amélioré|optimisé)\b.*\b(de\s+\d+%|par\s+\d+)\b'
        ]

        # Indicateurs de faible spécificité (vague)
        low_specificity_indicators = [
            r'\b(quelques|plusieurs|divers|variés|multiple|différents)\b',
            r'\b(contribué à|participé à|impliqué dans)\b',
            r'\b(environ|approximativement|généralement|habituellement)\b',
            r'\b(travail|tâches|responsabilités|fonctions)\b.*\b(général|divers)\b'
        ]

        high_matches = sum(1 for pattern in high_specificity_indicators if re.search(pattern, text, re.IGNORECASE))
        low_matches = sum(1 for pattern in low_specificity_indicators if re.search(pattern, text, re.IGNORECASE))

        # Calcul du score de spécificité
        if high_matches + low_matches == 0:
            specificity_score = 0.5  # Neutre
        else:
            specificity_score = high_matches / (high_matches + low_matches)

        # Niveau de spécificité
        if specificity_score >= 0.7:
            level = 'high'
        elif specificity_score >= 0.4:
            level = 'medium'
        else:
            level = 'low'

        return {
            'specificity_level': level,
            'score': round(specificity_score, 3),
            'high_specificity_matches': high_matches,
            'low_specificity_matches': low_matches
        }

    def extract_achievements(self, text):
        """Extrait les réalisations et accomplissements"""
        if not text:
            return []

        achievement_patterns = [
            # Pattern: Action + Résultat + Métrique
            r'(développé|créé|implémenté|optimisé|amélioré|réduit|augmenté).*?(\d+%|\d+\s*(fois|mois|ans?))',
            # Pattern: Réduction de coût/temps
            r'(réduit|diminué|optimisé).*?(coût|temps|délai).*?(\d+%|\d+\s*(jours?|heures?|mois))',
            # Pattern: Augmentation de performance
            r'(augmenté|amélioré).*?(performance|efficacité|productivité).*?(\d+%|\d+\s*(fois))',
            # Pattern: Gestion d'équipe/projet
            r'(mené|géré|directé).*?(équipe|projet).*?(\d+\s*(personnes?|membres?))'
        ]

        achievements = []

        for pattern in achievement_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                achievement = match.group().strip()
                if len(achievement) > 10:  # Filtrer les matches trop courts
                    achievements.append(achievement)

        return achievements

    def calculate_professionalism_score(self, text):
        """Calcule un score de professionnalisme"""
        if not text:
            return {'professionalism_level': 'unknown', 'score': 0.0}

        # Indicateurs de professionnalisme positif
        professional_indicators = [
            r'\b(collaboration|synergie|excellence|innovation|efficacité|qualité)\b',
            r'\b(stratégie|vision|objectif|mission|valeur)\b',
            r'\b(optimisation|amélioration continue|best practices|standards)\b',
            r'\b(leadership|management|coordination|supervision)\b'
        ]

        # Indicateurs de manque de professionnalisme
        unprofessional_indicators = [
            r'\b(genre|style|truc|machin|bidule)\b',  # Langage trop informel
            r'\b(grave|vraiment|trop|super|hyper)\b',  # Exagérations informelles
            r'\b(\blol\b|\bmdr\b|\bptdr\b)\b',  # Argot internet
            r'\!{2,}',  # Points d'exclamation multiples
        ]

        professional_matches = sum(1 for pattern in professional_indicators if re.search(pattern, text, re.IGNORECASE))
        unprofessional_matches = sum(1 for pattern in unprofessional_indicators if re.search(pattern, text, re.IGNORECASE))

        # Calcul du score
        total_indicators = len(professional_indicators) + len(unprofessional_indicators)
        if total_indicators == 0:
            professionalism_score = 0.5
        else:
            professionalism_score = (professional_matches - unprofessional_matches) / total_indicators + 0.5

        # Normalisation entre 0 et 1
        professionalism_score = max(0.0, min(1.0, professionalism_score))

        # Niveau de professionnalisme
        if professionalism_score >= 0.8:
            level = 'high'
        elif professionalism_score >= 0.6:
            level = 'medium'
        else:
            level = 'low'

        return {
            'professionalism_level': level,
            'score': round(professionalism_score, 3),
            'professional_indicators': professional_matches,
            'unprofessional_indicators': unprofessional_matches
        }