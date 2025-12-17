# ============================================================
# TEST COMPLET DU SERVICE IA SMART CAREER HUB  (VERSION CORRIGÉE)
# ============================================================

Write-Host "TEST COMPLET DU SERVICE IA SMART CAREER HUB" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Green
Write-Host "Debut des tests: $(Get-Date)" -ForegroundColor Cyan
Write-Host ""

# ------------------------------
# INITIALISATION CORRECTE
# ------------------------------
$global:successCount = 0
$global:totalTests = 0
$baseUrl = "http://localhost:5000/ai"

# ------------------------------
# Fonction générique de test
# ------------------------------
function Invoke-Test {
    param(
        [string]$TestName,
        [string]$Url,
        [string]$Method = "GET",
        [object]$Body = $null
    )

    $script:totalTests++
    Write-Host "Test $script:totalTests/8: $TestName..." -ForegroundColor Yellow

    try {
        if ($Method -eq "POST" -and $Body -ne $null) {
            $jsonBody = $Body | ConvertTo-Json -Depth 10 -Compress
            $response = Invoke-RestMethod -Uri $Url -Method $Method -Body $jsonBody -ContentType "application/json"
        }
        else {
            $response = Invoke-RestMethod -Uri $Url -Method $Method
        }

        Write-Host "SUCCES: $TestName" -ForegroundColor Green
        $script:successCount++

        return $response
    }
    catch {
        Write-Host "ECHEC: $TestName" -ForegroundColor Red
        Write-Host "   Erreur: $($_.Exception.Message)" -ForegroundColor Red
        return $null
    }
}

# ------------------------------
# TESTS
# ------------------------------

Write-Host "`nTEST DE SANTE DU SERVICE" -ForegroundColor Magenta
$healthResult = Invoke-Test -TestName "Health Check" -Url "$baseUrl/health"

Write-Host "`nTEST DE MATCHING IA" -ForegroundColor Magenta
$matchData = @{
    offre = @{
        id = 1
        titre = "Developpeur Senior Java Spring Boot"
        description = "Poste senior necessitant Java, Spring Boot, Docker, Kubernetes et AWS."
    }
    candidates = @(
        @{
            id = 1
            nom = "Jean"
            prenom = "Expert"
            competences = @("Java","Spring Boot","Docker","Kubernetes","AWS")
        }
    )
}
$matchResult = Invoke-Test -TestName "Matching de Candidats" -Url "$baseUrl/match-candidates" -Method "POST" -Body $matchData

Write-Host "`nTEST D'ANALYSE DE PROFIL" -ForegroundColor Magenta
$profileData = @{
    candidate_profile = @{
        id = 1
        nom = "Dupont"
        prenom = "Jean"
        competences = @("Java", "Spring Boot", "Docker")
        experience = 5
        education = "Master"
        certifications = @()
        projets = @()
        langues = @("Francais", "Anglais")
        soft_skills = @("Communication", "Travail d'équipe")
    }
    offre_requirements = @{
        titre = "Dev Java"
        description = "Spring Boot requis"
        competences_requises = @("Java", "Spring Boot")
        experience_requise = 3
        education_requise = "Master"
        certifications_requises = @()
        langues_requises = @("Francais")
        soft_skills_requis = @("Communication")
    }
}
$profileResult = Invoke-Test -TestName "Analyse de Profil" -Url "$baseUrl/analyze-profile" -Method "POST" -Body $profileData

Write-Host "`nTEST DE DETECTION DE FRAUDE" -ForegroundColor Magenta
$fraudData = @{
    candidate_profile = @{
        id = 1
        nom = "Dubois"
        prenom = "Marc"
        experience = 5
        competences = @("Java", "Python", "AI")
    }
}
$fraudResult = Invoke-Test -TestName "Detection de Fraude" -Url "$baseUrl/detect-fraud" -Method "POST" -Body $fraudData

Write-Host "`nTEST DE GENERATION DE RAPPORT" -ForegroundColor Magenta
$reportData = @{
    candidate_profile = @{
        id = 1
        nom = "Laurent"
        prenom = "Sophie"
        competences = @("Java", "Spring Boot")
    }
    offre = @{
        id = 1
        titre = "Dev Java"
    }
}
$reportResult = Invoke-Test -TestName "Generation de Rapport" -Url "$baseUrl/generate-report" -Method "POST" -Body $reportData

Write-Host "`nTEST D'ANALYSE DES COMPETENCES" -ForegroundColor Magenta
$skillsData = @{
    type = "offre"
    data = @{
        titre = "Developpeur Full Stack JS"
        description = "React Node Mongo"
    }
}
$skillsResult = Invoke-Test -TestName "Analyse des Competences" -Url "$baseUrl/analyze-skills" -Method "POST" -Body $skillsData

Write-Host "`nTEST DE VALIDATION DE DONNEES" -ForegroundColor Magenta
$validationData = @{
    type = "candidate"
    data = @{
        nom = "Dupont"
        prenom = "Jean"
    }
}
$validationResult = Invoke-Test -TestName "Validation de Donnees" -Url "$baseUrl/validate-data" -Method "POST" -Body $validationData

Write-Host "`nTEST D'ANALYSE PAR LOT" -ForegroundColor Magenta
$batchData = @{
    applications = @(
        @{
            candidate_profile = @{
                id = 1
                nom = "C1"
            }
        }
    )
}
$batchResult = Invoke-Test -TestName "Analyse par Lot" -Url "$baseUrl/batch-analysis" -Method "POST" -Body $batchData

# ------------------------------
# Résumé
# ------------------------------

Write-Host "`nRESUME DES TESTS" -ForegroundColor Green
Write-Host "================" -ForegroundColor Green
Write-Host "Tests reussis: $successCount/$totalTests" -ForegroundColor Cyan

if ($totalTests -gt 0) {
    Write-Host "Taux de succes: $([math]::Round(($successCount/$totalTests)*100, 2))%" -ForegroundColor Cyan
} else {
    Write-Host "Taux de succes: N/A (aucun test exécuté)" -ForegroundColor Yellow
}

Write-Host "Fin des tests: $(Get-Date)" -ForegroundColor Cyan

if ($successCount -eq $totalTests -and $totalTests -gt 0) {
    Write-Host "`nTOUS LES TESTS ONT REUSSI !" -ForegroundColor Green
} else {
    Write-Host "`nCertains tests ont echoue." -ForegroundColor Yellow
}
