import re
import logging
from collections import Counter

class SkillExtractor:
    def __init__(self):
        self.logger = logging.getLogger(__name__)

        # Base de données de compétences techniques
        self.technical_skills = {
            'programming_languages': [
                'java', 'python', 'javascript', 'typescript', 'c#', 'c++', 'php', 'ruby', 'go', 'rust',
                'swift', 'kotlin', 'scala', 'r', 'matlab', 'perl', 'haskell', 'elixir'
            ],
            'frameworks': [
                'spring', 'spring boot', 'django', 'flask', 'react', 'angular', 'vue', 'node.js', 'express',
                'laravel', 'ruby on rails', 'asp.net', 'react native', 'flutter', 'xamarin', 'tensorflow',
                'pytorch', 'keras', 'hadoop', 'spark', 'kafka'
            ],
            'databases': [
                'mysql', 'postgresql', 'mongodb', 'redis', 'oracle', 'sql server', 'cassandra', 'elasticsearch',
                'dynamodb', 'couchbase', 'neo4j', 'mariaDB', 'sqlite'
            ],
            'cloud_platforms': [
                'aws', 'azure', 'google cloud', 'docker', 'kubernetes', 'terraform', 'ansible', 'jenkins',
                'gitlab ci', 'github actions', 'helm', 'istio', 'prometheus', 'grafana'
            ],
            'tools_methodologies': [
                'git', 'jira', 'confluence', 'agile', 'scrum', 'kanban', 'devops', 'ci/cd', 'tdd', 'bdd',
                'microservices', 'rest api', 'graphql', 'soap', 'oauth', 'jwt', 'oauth2'
            ]
        }

        # Compétences comportementales (soft skills)
        self.soft_skills = [
            'communication', 'teamwork', 'leadership', 'problem solving', 'critical thinking',
            'adaptability', 'creativity', 'time management', 'conflict resolution', 'emotional intelligence',
            'negotiation', 'presentation', 'mentoring', 'decision making', 'strategic thinking',
            'customer focus', 'analytical thinking', 'innovation', 'collaboration', 'resilience'
        ]

        # Niveaux de maîtrise
        self.proficiency_levels = {
            'beginner': ['notions', 'débutant', 'initiation', 'base'],
            'intermediate': ['intermédiaire', 'avancé', 'expérimenté', 'bonne maîtrise'],
            'expert': ['expert', 'maîtrise', 'spécialiste', 'certifié']
        }

    def extract_from_offre(self, offre):
        """
        Extrait les compétences requises d'une offre d'emploi
        """
        try:
            text = self._prepare_text(offre)
            skills_found = self._extract_skills_from_text(text)

            return {
                'required_skills': skills_found['technical'],
                'preferred_skills': self._identify_preferred_skills(text),
                'soft_skills_required': skills_found['soft'],
                'experience_level': self._extract_experience_level(text),
                'technologies_mentioned': self._extract_technologies(text),
                'analysis_confidence': 0.85
            }

        except Exception as e:
            self.logger.error(f"Erreur extraction compétences offre: {str(e)}")
            return self._get_default_offre_skills()

    def extract_from_candidate(self, candidate_profile):
        """
        Extrait les compétences d'un profil candidat
        """
        try:
            text = self._prepare_candidate_text(candidate_profile)
            skills_found = self._extract_skills_from_text(text)

            # Analyse des niveaux de maîtrise
            proficiency_analysis = self._analyze_skill_proficiency(text, skills_found['technical'])

            return {
                'technical_skills': skills_found['technical'],
                'soft_skills': skills_found['soft'],
                'skill_categories': self._categorize_skills(skills_found['technical']),
                'proficiency_levels': proficiency_analysis,
                'skill_diversity_score': self._calculate_diversity_score(skills_found['technical']),
                'specialization_area': self._identify_specialization(skills_found['technical']),
                'missing_popular_skills': self._identify_missing_skills(skills_found['technical']),
                'analysis_confidence': 0.8
            }

        except Exception as e:
            self.logger.error(f"Erreur extraction compétences candidat: {str(e)}")
            return self._get_default_candidate_skills()

    def _prepare_text(self, offre):
        """Prépare le texte de l'offre pour l'analyse"""
        titre = offre.get('titre', '')
        description = offre.get('description', '')
        return f"{titre} {description}".lower()

    def _prepare_candidate_text(self, candidate):
        """Prépare le texte du candidat pour l'analyse"""
        parts = [
            candidate.get('description', ''),
            candidate.get('resume_text', ''),
            ' '.join(candidate.get('competences', [])),
            ' '.join([exp.get('description', '') for exp in candidate.get('experiences', [])]),
            ' '.join([edu.get('description', '') for edu in candidate.get('formations', [])])
        ]
        return ' '.join(parts).lower()

    def _extract_skills_from_text(self, text):
        """Extrait les compétences techniques et comportementales du texte"""
        technical_skills_found = []
        soft_skills_found = []

        # Recherche des compétences techniques
        for category, skills in self.technical_skills.items():
            for skill in skills:
                if self._is_skill_mentioned(skill, text):
                    technical_skills_found.append({
                        'skill': skill,
                        'category': category,
                        'confidence': self._calculate_skill_confidence(skill, text)
                    })

        # Recherche des compétences comportementales
        for skill in self.soft_skills:
            if skill in text:
                soft_skills_found.append(skill)

        return {
            'technical': technical_skills_found,
            'soft': soft_skills_found
        }

    def _is_skill_mentioned(self, skill, text):
        """Vérifie si une compétence est mentionnée dans le texte"""
        # Recherche exacte avec variations
        patterns = [
            rf'\b{re.escape(skill)}\b',
            rf'\b{re.escape(skill.replace(" ", "-"))}\b',
            rf'\b{re.escape(skill.replace(" ", ""))}\b'
        ]

        for pattern in patterns:
            if re.search(pattern, text, re.IGNORECASE):
                return True
        return False

    def _calculate_skill_confidence(self, skill, text):
        """Calcule la confiance de la détection d'une compétence"""
        confidence = 0.5

        # Augmente la confiance si le skill est mentionné plusieurs fois
        count = len(re.findall(rf'\b{re.escape(skill)}\b', text, re.IGNORECASE))
        if count >= 2:
            confidence += 0.3
        elif count >= 1:
            confidence += 0.1

        # Augmente la confiance si le skill est dans un contexte technique
        technical_context_indicators = ['expérience', 'maîtrise', 'connaissance', 'compétence', 'développement']
        context_matches = sum(1 for indicator in technical_context_indicators if indicator in text)
        if context_matches >= 2:
            confidence += 0.2

        return min(1.0, confidence)

    def _identify_preferred_skills(self, text):
        """Identifie les compétences préférées (nice-to-have)"""
        preferred_indicators = [
            'serait un plus', 'atout', 'apprécié', 'souhaitable', 'bonus',
            'idéalement', 'optionnel', 'préférence'
        ]

        preferred_skills = []
        for indicator in preferred_indicators:
            if indicator in text:
                # Extraire les compétences autour de l'indicateur
                context = self._extract_context_around_indicator(text, indicator)
                skills_in_context = self._extract_skills_from_text(context)
                preferred_skills.extend([s['skill'] for s in skills_in_context['technical']])

        return list(set(preferred_skills))

    def _extract_experience_level(self, text):
        """Extrait le niveau d'expérience requis"""
        level_indicators = {
            'junior': ['junior', 'débutant', 'première expérience', 'jeune diplômé'],
            'intermediate': ['intermédiaire', 'expérimenté', 'confirmé', 'mid-level'],
            'senior': ['senior', 'expert', 'lead', 'principal', 'architect'],
            'executive': ['directeur', 'manager', 'head of', 'cto', 'vp']
        }

        for level, indicators in level_indicators.items():
            for indicator in indicators:
                if indicator in text:
                    return level

        return 'not_specified'

    def _extract_technologies(self, text):
        """Extrait les technologies spécifiques mentionnées"""
        technologies = []

        # Patterns pour les versions (Java 8, Python 3.9, etc.)
        version_patterns = [
            r'(java)\s*(\d+|SE|EE)',
            r'(python)\s*(\d+\.\d+)',
            r'(node\.?js)\s*(\d+\.\d+)',
            r'(react)\s*(\d+)',
            r'(angular)\s*(\d+)'
        ]

        for pattern in version_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                technologies.append(f"{match.group(1)} {match.group(2)}")

        return technologies

    def _analyze_skill_proficiency(self, text, technical_skills):
        """Analyse les niveaux de maîtrise des compétences"""
        proficiency = {}

        for skill_data in technical_skills:
            skill = skill_data['skill']
            proficiency_level = 'intermediate'  # Par défaut

            # Recherche d'indicateurs de niveau
            for level, indicators in self.proficiency_levels.items():
                for indicator in indicators:
                    if indicator in text:
                        # Vérifier si l'indicateur est proche de la compétence
                        if self._is_indicator_near_skill(text, skill, indicator):
                            proficiency_level = level
                            break

            proficiency[skill] = {
                'level': proficiency_level,
                'confidence': skill_data['confidence']
            }

        return proficiency

    def _is_indicator_near_skill(self, text, skill, indicator):
        """Vérifie si un indicateur de niveau est proche d'une compétence"""
        # Recherche dans une fenêtre de 50 caractères autour de la compétence
        skill_matches = list(re.finditer(rf'\b{re.escape(skill)}\b', text, re.IGNORECASE))
        indicator_matches = list(re.finditer(rf'\b{re.escape(indicator)}\b', text, re.IGNORECASE))

        for skill_match in skill_matches:
            for indicator_match in indicator_matches:
                distance = abs(skill_match.start() - indicator_match.start())
                if distance <= 100:  # 100 caractères de distance
                    return True

        return False

    def _categorize_skills(self, technical_skills):
        """Catégorise les compétences par domaine"""
        categories = {}

        for skill_data in technical_skills:
            category = skill_data['category']
            skill = skill_data['skill']

            if category not in categories:
                categories[category] = []

            categories[category].append(skill)

        return categories

    def _calculate_diversity_score(self, technical_skills):
        """Calcule un score de diversité des compétences"""
        if not technical_skills:
            return 0.0

        categories = set(skill['category'] for skill in technical_skills)
        unique_skills = len(set(skill['skill'] for skill in technical_skills))

        category_score = len(categories) / len(self.technical_skills) * 0.6
        breadth_score = min(1.0, unique_skills / 20) * 0.4  # Normalisé sur 20 compétences

        return round(category_score + breadth_score, 2)

    def _identify_specialization(self, technical_skills):
        """Identifie le domaine de spécialisation du candidat"""
        if not technical_skills:
            return "Généraliste"

        category_count = Counter(skill['category'] for skill in technical_skills)
        most_common_category = category_count.most_common(1)[0][0] if category_count else "unknown"

        specializations = {
            'programming_languages': 'Développeur Full-Stack',
            'frameworks': 'Développeur Spécialisé',
            'databases': 'Expert Base de Données',
            'cloud_platforms': 'Ingénieur Cloud/DevOps',
            'tools_methodologies': 'Ingénieur DevOps/Agile'
        }

        return specializations.get(most_common_category, "Développeur Polyvalent")

    def _identify_missing_skills(self, technical_skills):
        """Identifie les compétences populaires manquantes"""
        candidate_skills = set(skill['skill'] for skill in technical_skills)

        # Compétences les plus demandées (à adapter selon le marché)
        popular_skills = ['docker', 'kubernetes', 'aws', 'python', 'javascript', 'react', 'node.js']

        missing_skills = []
        for skill in popular_skills:
            if skill not in candidate_skills:
                missing_skills.append(skill)

        return missing_skills[:5]  # Retourne les 5 premiers

    def _extract_context_around_indicator(self, text, indicator, window_size=100):
        """Extrait le contexte autour d'un indicateur"""
        matches = list(re.finditer(re.escape(indicator), text, re.IGNORECASE))
        if not matches:
            return ""

        first_match = matches[0]
        start = max(0, first_match.start() - window_size)
        end = min(len(text), first_match.end() + window_size)

        return text[start:end]

    def _get_default_offre_skills(self):
        """Retourne des compétences par défaut pour une offre"""
        return {
            'required_skills': [],
            'preferred_skills': [],
            'soft_skills_required': [],
            'experience_level': 'not_specified',
            'technologies_mentioned': [],
            'analysis_confidence': 0.0
        }

    def _get_default_candidate_skills(self):
        """Retourne des compétences par défaut pour un candidat"""
        return {
            'technical_skills': [],
            'soft_skills': [],
            'skill_categories': {},
            'proficiency_levels': {},
            'skill_diversity_score': 0.0,
            'specialization_area': 'Non spécifié',
            'missing_popular_skills': [],
            'analysis_confidence': 0.0
        }