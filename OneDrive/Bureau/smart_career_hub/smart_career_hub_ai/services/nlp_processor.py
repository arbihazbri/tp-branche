import re
import logging
from collections import Counter
import numpy as np

class NLPProcessor:
    def __init__(self):
        self.logger = logging.getLogger(__name__)

        # Stop words français
        self.french_stop_words = set([
            'le', 'la', 'les', 'de', 'des', 'du', 'et', 'est', 'en', 'un', 'une', 'dans',
            'par', 'pour', 'au', 'aux', 'avec', 'sur', 'son', 'ses', 'qui', 'que', 'qu',
            'ce', 'cette', 'ces', 'dans', 'pour', 'avec', 'sans', 'sous', 'vers', 'depuis',
            'jusque', 'pendant', 'avant', 'après', 'contre', 'chez', 'entre', 'parmi',
            'mais', 'ou', 'où', 'donc', 'car', 'ni', 'or', 'ne', 'pas', 'plus', 'moins',
            'très', 'trop', 'peu', 'assez', 'tout', 'tous', 'toute', 'toutes', 'rien',
            'quelque', 'certain', 'chaque', 'plusieurs', 'aucun', 'nul', 'tel', 'même'
        ])

    def preprocess_text(self, text):
        """Prétraitement du texte pour analyse NLP"""
        if not text:
            return ""

        # Conversion en minuscules
        text = text.lower()

        # Suppression des caractères spéciaux mais conservation des accents
        text = re.sub(r'[^\w\sàâäéèêëîïôöùûüç]', ' ', text)

        # Suppression des nombres seuls
        text = re.sub(r'\b\d+\b', ' ', text)

        # Suppression des espaces multiples
        text = re.sub(r'\s+', ' ', text).strip()

        return text

    def extract_keywords(self, text, max_keywords=10):
        """Extraction des mots-clés les plus importants"""
        processed_text = self.preprocess_text(text)
        words = processed_text.split()

        # Filtrage des stop words
        filtered_words = [word for word in words if word not in self.french_stop_words and len(word) > 2]

        # Comptage de fréquence
        word_freq = Counter(filtered_words)

        # Retour des mots-clés les plus fréquents
        return [word for word, count in word_freq.most_common(max_keywords)]

    def calculate_text_similarity(self, text1, text2):
        """Calcule la similarité entre deux textes (cosine similarity basique)"""
        if not text1 or not text2:
            return 0.0

        # Extraction des mots-clés
        keywords1 = set(self.extract_keywords(text1))
        keywords2 = set(self.extract_keywords(text2))

        if not keywords1 or not keywords2:
            return 0.0

        # Similarité de Jaccard
        intersection = len(keywords1.intersection(keywords2))
        union = len(keywords1.union(keywords2))

        return intersection / union if union > 0 else 0.0

    def analyze_sentiment(self, text):
        """Analyse sentimentale basique du texte"""
        if not text:
            return {'sentiment': 'neutral', 'score': 0.0}

        # Mots positifs et négatifs (liste basique)
        positive_words = [
            'excellent', 'parfait', 'exceptionnel', 'remarquable', 'superbe',
            'compétent', 'talentueux', 'motivé', 'dynamique', 'créatif',
            'innovant', 'efficace', 'performant', 'réussi', 'accomplissement'
        ]

        negative_words = [
            'difficile', 'problème', 'échec', 'manque', 'faible', 'mauvais',
            'insuffisant', 'limité', 'défi', 'challenge', 'compliqué', 'complexe'
        ]

        text_lower = text.lower()
        positive_count = sum(1 for word in positive_words if word in text_lower)
        negative_count = sum(1 for word in negative_words if word in text_lower)

        total_words = len(text_lower.split())
        if total_words == 0:
            return {'sentiment': 'neutral', 'score': 0.0}

        positive_score = positive_count / total_words
        negative_score = negative_count / total_words

        if positive_score > negative_score:
            sentiment = 'positive'
            score = positive_score - negative_score
        elif negative_score > positive_score:
            sentiment = 'negative'
            score = negative_score - positive_score
        else:
            sentiment = 'neutral'
            score = 0.0

        return {
            'sentiment': sentiment,
            'score': round(score, 3),
            'positive_words': positive_count,
            'negative_words': negative_count
        }

    def extract_entities(self, text):
        """Extraction d'entités nommées basique"""
        entities = {
            'technologies': [],
            'companies': [],
            'locations': [],
            'dates': []
        }

        # Extraction de technologies (simplifiée)
        tech_patterns = [
            r'\b(java|python|javascript|react|angular|vue|node\.js|spring)\b',
            r'\b(aws|azure|google cloud|docker|kubernetes)\b',
            r'\b(mysql|postgresql|mongodb|redis|oracle)\b'
        ]

        for pattern in tech_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            entities['technologies'].extend([match.group() for match in matches])

        # Extraction de dates (simplifiée)
        date_patterns = [
            r'\b(20\d{2})\b',  # Années
            r'\b(janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre)\b'
        ]

        for pattern in date_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            entities['dates'].extend([match.group() for match in matches])

        return entities

    def calculate_readability_score(self, text):
        """Calcule un score de lisibilité (simplifié)"""
        if not text:
            return 0.0

        sentences = re.split(r'[.!?]+', text)
        words = text.split()

        if len(sentences) == 0 or len(words) == 0:
            return 0.0

        # Nombre moyen de mots par phrase
        avg_sentence_length = len(words) / len(sentences)

        # Pourcentage de mots longs (plus de 6 caractères)
        long_words = [word for word in words if len(word) > 6]
        long_word_ratio = len(long_words) / len(words)

        # Score de lisibilité simplifié
        readability_score = max(0, 100 - (avg_sentence_length * 1.5 + long_word_ratio * 100))

        return round(readability_score, 2)

    def extract_experience_duration(self, text):
        """Extrait la durée d'expérience mentionnée"""
        duration_patterns = [
            r'(\d+)\s*(an|ans|année|années)',
            r'(\d+)\s*(mois)',
            r'(\d+)\s*(an|ans)\s*(\d+)\s*(mois)'
        ]

        total_months = 0

        for pattern in duration_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                if 'mois' in match.group().lower():
                    if 'an' in match.group().lower():
                        # Format "X ans Y mois"
                        years = int(match.group(1))
                        months = int(match.group(3))
                        total_months += years * 12 + months
                    else:
                        # Format "X mois"
                        total_months += int(match.group(1))
                elif 'an' in match.group().lower():
                    # Format "X ans"
                    total_months += int(match.group(1)) * 12

        return total_months

    def analyze_writing_style(self, text):
        """Analyse le style d'écriture"""
        if not text:
            return {'style': 'unknown', 'confidence': 0.0}

        words = text.split()
        sentences = re.split(r'[.!?]+', text)

        if len(words) == 0 or len(sentences) == 0:
            return {'style': 'unknown', 'confidence': 0.0}

        # Métriques de style
        avg_sentence_length = len(words) / len(sentences)
        avg_word_length = sum(len(word) for word in words) / len(words)

        # Détection de style formel
        formal_indicators = ['je soussigné', 'certifie', 'déclare', 'honneur', 'respectueusement']
        formal_count = sum(1 for indicator in formal_indicators if indicator in text.lower())

        # Détection de style technique
        technical_indicators = ['architecture', 'framework', 'api', 'microservices', 'devops']
        technical_count = sum(1 for indicator in technical_indicators if indicator in text.lower())

        # Classification du style
        if formal_count >= 2:
            style = 'formal'
            confidence = min(1.0, formal_count / len(formal_indicators))
        elif technical_count >= 3:
            style = 'technical'
            confidence = min(1.0, technical_count / len(technical_indicators))
        elif avg_sentence_length > 15:
            style = 'descriptive'
            confidence = 0.7
        else:
            style = 'conversational'
            confidence = 0.6

        return {
            'style': style,
            'confidence': round(confidence, 2),
            'metrics': {
                'avg_sentence_length': round(avg_sentence_length, 1),
                'avg_word_length': round(avg_word_length, 1),
                'vocabulary_richness': self._calculate_vocabulary_richness(text)
            }
        }

    def _calculate_vocabulary_richness(self, text):
        """Calcule la richesse du vocabulaire (type-token ratio)"""
        words = text.split()
        if not words:
            return 0.0

        unique_words = set(words)
        return len(unique_words) / len(words)