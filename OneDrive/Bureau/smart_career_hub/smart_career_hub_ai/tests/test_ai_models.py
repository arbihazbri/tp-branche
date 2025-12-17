import sys
import os
import json

# Ajouter le chemin du projet pour les imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.candidature_matcher import CandidateMatcher
from models.profile_analyzer import ProfileAnalyzer
from models.fraud_detector import FraudDetector
from models.report_generator import ReportGenerator
from services.skill_extractor import SkillExtractor
from utils.data_validation import DataValidator

def test_candidate_matcher():
    """Test du modèle de matching de candidats"""
    print("🧪 Test CandidateMatcher...")

    matcher = CandidateMatcher()

    # Données de test
    offre = {
        "id": 1,
        "titre": "Développeur Java Spring Boot Senior",
        "description": "Nous recherchons un développeur senior expérimenté en Java Spring Boot avec connaissance de Docker et Kubernetes. Compétences en microservices et architecture cloud requises."
    }

    candidates = [
        {
            "id": 1,
            "nom": "Dupont",
            "prenom": "Jean",
            "competences": ["Java", "Spring Boot", "Docker", "MySQL", "Microservices"],
            "description": "Développeur senior avec 5 ans d'expérience en Java Spring Boot"
        },
        {
            "id": 2,
            "nom": "Martin",
            "prenom": "Marie",
            "competences": ["Python", "Django", "JavaScript", "React"],
            "description": "Développeuse full-stack spécialisée Python et React"
        },
        {
            "id": 3,
            "nom": "Bernard",
            "prenom": "Pierre",
            "competences": ["Java", "Spring Boot", "Kubernetes", "AWS", "Architecture Cloud"],
            "description": "Architecte cloud et expert Java avec 8 ans d'expérience"
        }
    ]

    results = matcher.match(offre, candidates)

    print(f"✅ Matching testé: {len(results)} résultats")
    print(f"📊 Meilleur score: {results[0]['match_score'] if results else 'N/A'}")

    # Vérifications de base
    assert len(results) == 3, "Devrait retourner 3 résultats"
    assert results[0]['match_score'] >= results[-1]['match_score'], "Devrait être trié par score"

    print("✅ CandidateMatcher: TESTS RÉUSSIS\n")

def test_profile_analyzer():
    """Test de l'analyseur de profil"""
    print("🧪 Test ProfileAnalyzer...")

    analyzer = ProfileAnalyzer()

    candidate_profile = {
        "id": 1,
        "nom": "Dupont",
        "prenom": "Jean",
        "competences": ["Java", "Spring Boot", "Docker", "Kubernetes", "AWS", "SQL"],
        "description": "Développeur backend expérimenté avec 5 ans d'expérience en architectures microservices. Forte expertise en Spring Boot et cloud computing.",
        "experiences": [
            {"poste": "Développeur Senior", "entreprise": "TechCorp", "duree": "3 ans"},
            {"poste": "Développeur", "entreprise": "StartUp", "duree": "2 ans"}
        ]
    }

    offre_requirements = {
        "titre": "Développeur Java Cloud",
        "description": "Poste nécessitant Java Spring Boot et expérience cloud"
    }

    analysis = analyzer.analyze(candidate_profile, offre_requirements)

    print(f"✅ Analyse de profil testée")
    print(f"📊 Score global: {analysis['overall_score']}")
    print(f"🛠️ Compétences techniques: {len(analysis['technical_skills']['skills_list'])}")

    # Vérifications de base
    assert 'overall_score' in analysis, "Devrait avoir un score global"
    assert 'technical_skills' in analysis, "Devrait avoir une analyse technique"
    assert 'soft_skills' in analysis, "Devrait avoir une analyse des soft skills"

    print("✅ ProfileAnalyzer: TESTS RÉUSSIS\n")

def test_fraud_detector():
    """Test du détecteur de fraude"""
    print("🧪 Test FraudDetector...")

    detector = FraudDetector()

    candidate_profile = {
        "id": 1,
        "nom": "Dubois",
        "prenom": "Marc",
        "competences": ["Java", "Python", "JavaScript", "React", "Node.js", "Docker", "Kubernetes", "AWS", "Azure", "GCP", "SQL", "NoSQL", "Machine Learning", "AI"],
        "description": "Expert exceptionnel dans tous les domaines du développement. Toujours le meilleur de ma promotion avec des résultats parfaits. Maîtrise parfaite de toutes les technologies modernes.",
        "experiences": [
            {"poste": "CTO", "entreprise": "BigTech", "duree": "1 an"},
            {"poste": "Lead Architect", "entreprise": "MegaCorp", "duree": "6 mois"},
            {"poste": "Senior Developer", "entreprise": "StartUp", "duree": "3 mois"}
        ],
        "age": 22
    }

    fraud_analysis = detector.analyze(candidate_profile)

    print(f"✅ Détection de fraude testée")
    print(f"🚩 Niveau de risque: {fraud_analysis['risk_level']}")
    print(f"📊 Score de risque: {fraud_analysis['risk_score']}")
    print(f"⚠️ Drapeaux rouges: {len(fraud_analysis['red_flags'])}")

    # Vérifications de base
    assert 'risk_level' in fraud_analysis, "Devrait avoir un niveau de risque"
    assert 'red_flags' in fraud_analysis, "Devrait avoir des drapeaux rouges"

    print("✅ FraudDetector: TESTS RÉUSSIS\n")

def test_report_generator():
    """Test du générateur de rapports"""
    print("🧪 Test ReportGenerator...")

    generator = ReportGenerator()

    candidate_profile = {
        "id": 1,
        "nom": "Laurent",
        "prenom": "Sophie",
        "competences": ["Java", "Spring Boot", "Microservices", "Docker"],
        "description": "Développeuse expérimentée avec 4 ans d'expérience"
    }

    offre = {
        "id": 1,
        "titre": "Développeur Java Backend",
        "description": "Poste de développeur backend Java Spring Boot"
    }

    match_data = {
        "match_score": 0.85,
        "overall_score": 0.82
    }

    report = generator.generate_comprehensive_report(candidate_profile, offre, match_data)

    print(f"✅ Génération de rapport testée")
    print(f"📋 Type de rapport: {report['metadata']['report_type']}")
    print(f"📊 Résumé exécuté généré: {'executive_summary' in report}")
    print(f"🛠️ Analyse technique générée: {'technical_analysis' in report}")

    # Vérifications de base
    assert 'executive_summary' in report, "Devrait avoir un résumé exécutif"
    assert 'technical_analysis' in report, "Devrait avoir une analyse technique"
    assert 'interview_recommendations' in report, "Devrait avoir des recommandations d'entretien"

    print("✅ ReportGenerator: TESTS RÉUSSIS\n")

def test_skill_extractor():
    """Test de l'extracteur de compétences"""
    print("🧪 Test SkillExtractor...")

    extractor = SkillExtractor()

    # Test extraction depuis une offre
    offre = {
        "titre": "Développeur Full Stack JavaScript",
        "description": "Nous recherchons un développeur full stack avec React, Node.js, et MongoDB. Expérience avec Docker et AWS serait un plus."
    }

    offre_skills = extractor.extract_from_offre(offre)

    print(f"✅ Extraction depuis offre testée")
    print(f"🛠️ Compétences requises: {len(offre_skills['required_skills'])}")
    print(f"⭐ Compétences préférées: {len(offre_skills['preferred_skills'])}")

    # Test extraction depuis un candidat
    candidate_profile = {
        "competences": ["JavaScript", "React", "Node.js", "Python"],
        "description": "Développeur full stack avec 3 ans d'expérience en React et Node.js"
    }

    candidate_skills = extractor.extract_from_candidate(candidate_profile)

    print(f"✅ Extraction depuis candidat testée")
    print(f"🛠️ Compétences techniques: {len(candidate_skills['technical_skills'])}")
    print(f"🎯 Domaine de spécialisation: {candidate_skills['specialization_area']}")

    # Vérifications de base
    assert 'required_skills' in offre_skills, "Offre devrait avoir des compétences requises"
    assert 'technical_skills' in candidate_skills, "Candidat devrait avoir des compétences techniques"

    print("✅ SkillExtractor: TESTS RÉUSSIS\n")

def test_data_validator():
    """Test du validateur de données"""
    print("🧪 Test DataValidator...")

    validator = DataValidator()

    # Test validation candidat
    candidate_data = {
        "nom": "Dupont",
        "prenom": "Jean",
        "email": "jean.dupont@example.com",
        "competences": ["Java", "Spring Boot"],
        "experiences": [
            {
                "poste": "Développeur",
                "entreprise": "TechCorp",
                "date_debut": "2020-01-01",
                "date_fin": "2022-12-31"
            }
        ]
    }

    candidate_validation = validator.validate_candidate_data(candidate_data)

    print(f"✅ Validation candidat testée")
    print(f"📊 Score de validation: {candidate_validation['score']}")
    print(f"❌ Erreurs: {len(candidate_validation['errors'])}")
    print(f"⚠️ Avertissements: {len(candidate_validation['warnings'])}")

    # Test validation offre
    offre_data = {
        "titre": "Développeur Java",
        "description": "Poste de développeur Java Spring Boot avec expérience en cloud computing"
    }

    offre_validation = validator.validate_offre_data(offre_data)

    print(f"✅ Validation offre testée")
    print(f"📊 Score de validation: {offre_validation['score']}")

    # Vérifications de base
    assert candidate_validation['is_valid'] == True, "Candidat valide devrait passer"
    assert offre_validation['is_valid'] == True, "Offre valide devrait passer"

    print("✅ DataValidator: TESTS RÉUSSIS\n")

def run_all_tests():
    """Exécute tous les tests"""
    print("🚀 LANCEMENT DE TOUS LES TESTS IA\n")

    try:
        test_candidate_matcher()
        test_profile_analyzer()
        test_fraud_detector()
        test_report_generator()
        test_skill_extractor()
        test_data_validator()

        print("🎉 TOUS LES TESTS ONT RÉUSSI !")
        print("✅ La partie IA est complètement opérationnelle")

    except Exception as e:
        print(f"❌ Certains tests ont échoué: {e}")
        return False

    return True

if __name__ == "__main__":
    run_all_tests()