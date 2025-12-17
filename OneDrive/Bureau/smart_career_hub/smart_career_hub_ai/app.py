import os
import logging
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import json
import traceback

# Chargement de la configuration
load_dotenv()

# Configuration du logging
logging.basicConfig(
    level=os.getenv('LOG_LEVEL', 'INFO'),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/ai_service.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)

app = Flask(__name__)
CORS(app)

# Configuration pour gérer l'encodage
app.config['JSON_AS_ASCII'] = False
app.config['JSONIFY_PRETTYPRINT_REGULAR'] = True
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB

# Import et initialisation de tous les modèles IA
try:
    from models.candidature_matcher import CandidateMatcher
    from models.profile_analyzer import ProfileAnalyzer
    from models.fraud_detector import FraudDetector
    from models.report_generator import ReportGenerator
    from services.skill_extractor import SkillExtractor
    from services.nlp_processor import NLPProcessor
    from services.text_analyzer import TextAnalyzer
    from utils.data_validation import DataValidator

    # Initialisation des modèles
    candidate_matcher = CandidateMatcher()
    profile_analyzer = ProfileAnalyzer()
    fraud_detector = FraudDetector()
    report_generator = ReportGenerator()
    skill_extractor = SkillExtractor()
    nlp_processor = NLPProcessor()
    text_analyzer = TextAnalyzer()
    data_validator = DataValidator()

    logging.info("✅ Tous les modèles IA ont été initialisés avec succès")

except Exception as e:
    logging.error(f"❌ Erreur lors de l'initialisation des modèles IA: {str(e)}")
    logging.error(traceback.format_exc())
    # Fallback vers des modèles None
    candidate_matcher = None
    profile_analyzer = None
    fraud_detector = None
    report_generator = None
    skill_extractor = None
    nlp_processor = None
    text_analyzer = None
    data_validator = DataValidator()  # Toujours disponible

@app.before_request
def before_request():
    """Middleware pour gérer l'encodage et la validation"""
    if request.method in ['POST', 'PUT'] and request.content_type == 'application/json':
        try:
            # Forcer l'encodage UTF-8
            request.get_data()
        except Exception as e:
            logging.error(f"Erreur d'encodage dans la requête: {e}")

@app.route('/ai/health', methods=['GET'])
def health_check():
    """Endpoint de santé complet du service IA"""
    models_status = {
        'candidate_matcher': candidate_matcher is not None,
        'profile_analyzer': profile_analyzer is not None,
        'fraud_detector': fraud_detector is not None,
        'report_generator': report_generator is not None,
        'skill_extractor': skill_extractor is not None,
        'nlp_processor': nlp_processor is not None,
        'text_analyzer': text_analyzer is not None,
        'data_validator': data_validator is not None
    }

    return jsonify({
        "status": "healthy",
        "service": "Smart Career Hub AI",
        "version": "2.0.0",
        "models_loaded": models_status,
        "active_models": sum(1 for status in models_status.values() if status),
        "total_models": len(models_status)
    })

@app.route('/ai/match-candidates', methods=['POST'])
def match_candidates():
    """
    Matching intelligent entre une offre et des candidats
    """
    try:
        # Validation de la requête
        validation_result = data_validator.validate_ai_request(request.json, 'match-candidates')
        if not validation_result['is_valid']:
            return jsonify({
                "success": False,
                "error": "Données de requête invalides",
                "details": validation_result['errors']
            }), 400

        data = request.json
        offre = data.get('offre', {})
        candidates = data.get('candidates', [])

        logging.info(f"📥 Requête matching: {len(candidates)} candidats pour offre '{offre.get('titre', 'N/A')}'")

        # Validation des données d'entrée
        offre_validation = data_validator.validate_offre_data(offre)
        if not offre_validation['is_valid']:
            return jsonify({
                "success": False,
                "error": "Données d'offre invalides",
                "details": offre_validation['errors']
            }), 400

        # Utiliser le vrai modèle ou la simulation
        if candidate_matcher:
            results = candidate_matcher.match(offre, candidates)
            model_used = "IA"
            logging.info(f"✅ Matching IA terminé: {len(results)} résultats générés")
        else:
            results = _simulate_match(offre, candidates)
            model_used = "SIMULATION"
            logging.info(f"🔄 Matching simulé: {len(results)} résultats générés")

        # Analyse supplémentaire des compétences si disponible
        skill_analysis = None
        if skill_extractor and offre:
            skill_analysis = skill_extractor.extract_from_offre(offre)

        response_data = {
            "success": True,
            "results": results,
            "count": len(results),
            "model_used": model_used,
            "skill_analysis": skill_analysis,
            "metadata": {
                "offre_id": offre.get('id'),
                "candidates_processed": len(candidates),
                "timestamp": _get_timestamp()
            }
        }

        return jsonify(response_data)

    except Exception as e:
        logging.error(f"❌ Erreur dans match-candidates: {str(e)}")
        logging.error(traceback.format_exc())

        return jsonify({
            "success": False,
            "error": "Erreur interne du serveur",
            "details": str(e)
        }), 500

@app.route('/ai/analyze-profile', methods=['POST'])
def analyze_profile():
    """
    Analyse approfondie d'un profil candidat
    """
    try:
        # Validation de la requête
        validation_result = data_validator.validate_ai_request(request.json, 'analyze-profile')
        if not validation_result['is_valid']:
            return jsonify({
                "success": False,
                "error": "Données de requête invalides",
                "details": validation_result['errors']
            }), 400

        data = request.json
        candidate_profile = data.get('candidate_profile', {})
        offre_requirements = data.get('offre_requirements', {})

        logging.info(f"📥 Analyse profil: candidat {candidate_profile.get('id', 'N/A')}")

        # Validation des données du candidat
        candidate_validation = data_validator.validate_candidate_data(candidate_profile)
        if not candidate_validation['is_valid']:
            return jsonify({
                "success": False,
                "error": "Données candidat invalides",
                "details": candidate_validation['errors']
            }), 400

        # Utiliser le vrai modèle ou la simulation
        if profile_analyzer:
            analysis = profile_analyzer.analyze(candidate_profile, offre_requirements)
            model_used = "IA"
        else:
            analysis = _simulate_profile_analysis(candidate_profile, offre_requirements)
            model_used = "SIMULATION"

        # Analyse NLP supplémentaire si disponible
        nlp_insights = None
        if nlp_processor and candidate_profile.get('description'):
            nlp_insights = {
                'keywords': nlp_processor.extract_keywords(candidate_profile['description']),
                'sentiment': nlp_processor.analyze_sentiment(candidate_profile['description']),
                'readability': nlp_processor.calculate_readability_score(candidate_profile['description'])
            }

        return jsonify({
            "success": True,
            "analysis": analysis,
            "nlp_insights": nlp_insights,
            "model_used": model_used,
            "validation_score": candidate_validation['score'],
            "metadata": {
                "candidate_id": candidate_profile.get('id'),
                "timestamp": _get_timestamp()
            }
        })

    except Exception as e:
        logging.error(f"❌ Erreur dans analyze-profile: {str(e)}")
        logging.error(traceback.format_exc())

        return jsonify({
            "success": False,
            "error": "Erreur lors de l'analyse du profil"
        }), 500

@app.route('/ai/detect-fraud', methods=['POST'])
def detect_fraud():
    """
    Détection de fraudes et incohérences dans les profils
    """
    try:
        # Validation de la requête
        validation_result = data_validator.validate_ai_request(request.json, 'detect-fraud')
        if not validation_result['is_valid']:
            return jsonify({
                "success": False,
                "error": "Données de requête invalides",
                "details": validation_result['errors']
            }), 400

        data = request.json
        candidate_profile = data.get('candidate_profile', {})
        application_data = data.get('application_data', {})

        logging.info(f"📥 Détection fraude: candidat {candidate_profile.get('id', 'N/A')}")

        if fraud_detector:
            fraud_analysis = fraud_detector.analyze(candidate_profile, application_data)
            model_used = "IA"
        else:
            fraud_analysis = _simulate_fraud_analysis(candidate_profile)
            model_used = "SIMULATION"

        # Analyse de texte supplémentaire
        text_analysis = None
        if text_analyzer and candidate_profile.get('description'):
            text_analysis = {
                'exaggeration': text_analyzer.detect_exaggeration(candidate_profile['description']),
                'specificity': text_analyzer.analyze_specificity(candidate_profile['description']),
                'professionalism': text_analyzer.calculate_professionalism_score(candidate_profile['description'])
            }

        return jsonify({
            "success": True,
            "fraud_analysis": fraud_analysis,
            "text_analysis": text_analysis,
            "model_used": model_used,
            "metadata": {
                "candidate_id": candidate_profile.get('id'),
                "timestamp": _get_timestamp()
            }
        })

    except Exception as e:
        logging.error(f"❌ Erreur dans detect-fraud: {str(e)}")
        logging.error(traceback.format_exc())

        return jsonify({
            "success": False,
            "error": "Erreur lors de la détection de fraude"
        }), 500

@app.route('/ai/generate-report', methods=['POST'])
def generate_report():
    """
    Génération de rapport IA complet pour le recruteur
    """
    try:
        # Validation de la requête
        validation_result = data_validator.validate_ai_request(request.json, 'generate-report')
        if not validation_result['is_valid']:
            return jsonify({
                "success": False,
                "error": "Données de requête invalides",
                "details": validation_result['errors']
            }), 400

        data = request.json
        candidate_profile = data.get('candidate_profile', {})
        offre = data.get('offre', {})
        match_data = data.get('match_data', {})

        logging.info(f"📥 Génération rapport: candidat {candidate_profile.get('id', 'N/A')} pour offre {offre.get('id', 'N/A')}")

        if report_generator:
            report = report_generator.generate_comprehensive_report(candidate_profile, offre, match_data)
            model_used = "IA"
        else:
            report = _simulate_report(candidate_profile, offre, match_data)
            model_used = "SIMULATION"

        return jsonify({
            "success": True,
            "report": report,
            "model_used": model_used,
            "metadata": {
                "candidate_id": candidate_profile.get('id'),
                "offre_id": offre.get('id'),
                "timestamp": _get_timestamp()
            }
        })

    except Exception as e:
        logging.error(f"❌ Erreur dans generate-report: {str(e)}")
        logging.error(traceback.format_exc())

        return jsonify({
            "success": False,
            "error": "Erreur lors de la génération du rapport"
        }), 500

@app.route('/ai/analyze-skills', methods=['POST'])
def analyze_skills():
    """
    Analyse détaillée des compétences d'un candidat ou d'une offre
    """
    try:
        data = request.json
        analysis_type = data.get('type', 'candidate')  # 'candidate' ou 'offre'
        target_data = data.get('data', {})

        if not skill_extractor:
            return jsonify({
                "success": False,
                "error": "Service d'analyse des compétences indisponible"
            }), 503

        if analysis_type == 'candidate':
            result = skill_extractor.extract_from_candidate(target_data)
        elif analysis_type == 'offre':
            result = skill_extractor.extract_from_offre(target_data)
        else:
            return jsonify({
                "success": False,
                "error": "Type d'analyse non supporté"
            }), 400

        return jsonify({
            "success": True,
            "analysis_type": analysis_type,
            "skills_analysis": result,
            "metadata": {
                "timestamp": _get_timestamp()
            }
        })

    except Exception as e:
        logging.error(f"❌ Erreur dans analyze-skills: {str(e)}")
        return jsonify({
            "success": False,
            "error": "Erreur lors de l'analyse des compétences"
        }), 500

@app.route('/ai/batch-analysis', methods=['POST'])
def batch_analysis():
    """
    Analyse par lot de plusieurs candidatures
    """
    try:
        data = request.json
        applications = data.get('applications', [])

        logging.info(f"📥 Analyse par lot: {len(applications)} candidatures")

        results = []
        for i, app in enumerate(applications):
            try:
                candidate_profile = app.get('candidate_profile', {})
                offre = app.get('offre', {})

                # Matching
                match_score = 0.5
                if candidate_matcher:
                    match_score = candidate_matcher.calculate_match_score(candidate_profile, offre)

                # Analyse de profil
                profile_analysis = {}
                if profile_analyzer:
                    profile_analysis = profile_analyzer.analyze(candidate_profile, offre)

                # Détection de fraude
                fraud_analysis = {}
                if fraud_detector:
                    fraud_analysis = fraud_detector.analyze(candidate_profile, app)

                results.append({
                    "application_id": i + 1,
                    "candidate_id": candidate_profile.get('id'),
                    "offre_id": offre.get('id'),
                    "match_score": match_score,
                    "profile_analysis": profile_analysis,
                    "fraud_analysis": fraud_analysis,
                    "status": "completed"
                })

            except Exception as e:
                logging.error(f"❌ Erreur dans l'analyse de la candidature {i+1}: {str(e)}")
                results.append({
                    "application_id": i + 1,
                    "status": "error",
                    "error": str(e)
                })

        return jsonify({
            "success": True,
            "results": results,
            "processed": len(results),
            "successful": sum(1 for r in results if r['status'] == 'completed'),
            "failed": sum(1 for r in results if r['status'] == 'error'),
            "metadata": {
                "timestamp": _get_timestamp()
            }
        })

    except Exception as e:
        logging.error(f"❌ Erreur dans batch-analysis: {str(e)}")
        return jsonify({
            "success": False,
            "error": "Erreur lors de l'analyse par lot"
        }), 500

@app.route('/ai/validate-data', methods=['POST'])
def validate_data():
    """
    Validation de données (candidat ou offre)
    """
    try:
        data = request.json
        data_type = data.get('type', 'candidate')
        target_data = data.get('data', {})

        if data_type == 'candidate':
            result = data_validator.validate_candidate_data(target_data)
        elif data_type == 'offre':
            result = data_validator.validate_offre_data(target_data)
        else:
            return jsonify({
                "success": False,
                "error": "Type de données non supporté"
            }), 400

        return jsonify({
            "success": True,
            "validation_type": data_type,
            "validation_result": result,
            "metadata": {
                "timestamp": _get_timestamp()
            }
        })

    except Exception as e:
        logging.error(f"❌ Erreur dans validate-data: {str(e)}")
        return jsonify({
            "success": False,
            "error": "Erreur lors de la validation des données"
        }), 500

# Fonctions de simulation (fallback)
def _simulate_match(offre, candidates):
    """Simulation de matching en cas d'erreur des modèles IA"""
    results = []
    for i, candidate in enumerate(candidates):
        base_score = 0.3 + (i * 0.15)
        score = min(0.95, base_score)

        results.append({
            'candidate_id': candidate.get('id', i+1),
            'match_score': round(score, 2),
            'details': {
                'skill_match': round(score * 0.8, 2),
                'experience_match': round(score * 1.1, 2),
                'compatibility_score': round(score * 0.9, 2)
            },
            'recommendation': _get_recommendation(score),
            'strengths': ["Compétences alignées", "Profil prometteur"],
            'weaknesses': ["Expérience à confirmer", "Formation complémentaire"]
        })

    results.sort(key=lambda x: x['match_score'], reverse=True)
    return results

def _simulate_profile_analysis(candidate_profile, offre_requirements):
    """Simulation d'analyse de profil"""
    return {
        'soft_skills': {
            'communication': 0.7,
            'teamwork': 0.8,
            'problem_solving': 0.75,
            'leadership': 0.6,
            'adaptability': 0.8
        },
        'technical_skills': {
            'skills_list': candidate_profile.get('competences', [])[:5],
            'diversity_score': 0.7,
            'depth_score': 0.6
        },
        'experience_level': {
            'level': 'MID',
            'score': 0.65,
            'years_equivalent': 3.0
        },
        'qualification_analysis': {
            'status': 'WELL_QUALIFIED',
            'difference_score': 0,
            'recommendation': "Niveau de qualification approprié"
        },
        'overall_score': 0.68,
        'strengths': ["Profil technique solide", "Adaptabilité"],
        'improvement_areas': ["Leadership à développer"]
    }

def _simulate_fraud_analysis(candidate_profile):
    """Simulation de détection de fraude"""
    return {
        'risk_level': 'LOW',
        'risk_score': 0.2,
        'red_flags': [],
        'confidence': 0.8,
        'recommendations': ["Profil apparemment fiable - Procédure standard"]
    }

def _simulate_report(candidate_profile, offre, match_data):
    """Simulation de génération de rapport"""
    return {
        'executive_summary': {
            'overall_assessment': 'Bon candidat - À considérer',
            'key_strengths': ['Compétences alignées', 'Expérience pertinente'],
            'main_concerns': ['Vérification expérience spécifique'],
            'recommendation': 'Programmer entretien',
            'summary_score': match_data.get('match_score', 0.7)
        },
        'technical_analysis': {
            'skills_match': {
                'matching_skills': candidate_profile.get('competences', [])[:3],
                'match_percentage': 0.75
            }
        },
        'error': 'Rapport simulé - Modèle IA indisponible'
    }

def _get_recommendation(score):
    """Génère une recommandation basée sur le score"""
    if score >= 0.8:
        return "⭐ Excellent match - Candidat hautement recommandé"
    elif score >= 0.6:
        return "✅ Bon match - Candidat recommandé"
    elif score >= 0.4:
        return "ℹ️ Match moyen - À considérer"
    else:
        return "❌ Match faible - Non recommandé"

def _get_timestamp():
    """Retourne un timestamp formaté"""
    from datetime import datetime
    return datetime.now().isoformat()

# Gestion des erreurs globales
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "success": False,
        "error": "Endpoint non trouvé"
    }), 404

@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({
        "success": False,
        "error": "Méthode non autorisée"
    }), 405

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        "success": False,
        "error": "Erreur interne du serveur"
    }), 500

if __name__ == '__main__':
    port = int(os.getenv('FLASK_PORT', 5000))
    debug = os.getenv('FLASK_ENV') == 'development'

    logging.info(f"🚀 Service IA Smart Career Hub démarré sur le port {port}")
    logging.info(f"📊 Modèles chargés: CandidateMatcher={candidate_matcher is not None}, "
                 f"ProfileAnalyzer={profile_analyzer is not None}, "
                 f"FraudDetector={fraud_detector is not None}, "
                 f"ReportGenerator={report_generator is not None}")

    app.run(host='0.0.0.0', port=5000, debug=debug)

@app.route("/ai/analyze-profile", methods=["POST"])
def analyze_profile():
    try:
        data = request.get_json()

        candidate_profile = data.get("candidate_profile")
        offre_requirements = data.get("offre_requirements")

        if not candidate_profile or not offre_requirements:
            return jsonify({"error": "Missing fields"}), 400

        result = profile_analyzer.analyze(candidate_profile, offre_requirements)

        return jsonify(result), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500
