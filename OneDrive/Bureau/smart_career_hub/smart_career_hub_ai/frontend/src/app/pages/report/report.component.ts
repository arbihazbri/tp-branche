import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormBuilder, FormGroup, ReactiveFormsModule } from '@angular/forms';
import { MatCardModule } from '@angular/material/card';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatInputModule } from '@angular/material/input';
import { MatButtonModule } from '@angular/material/button';
import { MatProgressBarModule } from '@angular/material/progress-bar';
import { MatSnackBar, MatSnackBarModule } from '@angular/material/snack-bar';
import { MatIconModule } from '@angular/material/icon';
import { AiService } from '../../services/ai.service';

@Component({
  selector: 'app-report',
  standalone: true,
  imports: [
    CommonModule,
    ReactiveFormsModule,
    MatCardModule,
    MatFormFieldModule,
    MatInputModule,
    MatButtonModule,
    MatProgressBarModule,
    MatSnackBarModule,
    MatIconModule
  ],
  template: `
    <mat-card>
      <div class="header">
        <div>
          <h2>Génération de rapport</h2>
          <p>Produit un rapport complet pour le recruteur.</p>
        </div>
      </div>

      <form [formGroup]="form" (ngSubmit)="submit()">
        <mat-form-field appearance="outline">
          <mat-label>Profil candidat (JSON)</mat-label>
          <textarea matInput rows="6" formControlName="candidateJson"></textarea>
        </mat-form-field>
        <mat-form-field appearance="outline">
          <mat-label>Offre (JSON)</mat-label>
          <textarea matInput rows="4" formControlName="offreJson"></textarea>
        </mat-form-field>
        <mat-form-field appearance="outline">
          <mat-label>Données de match (JSON)</mat-label>
          <textarea matInput rows="3" formControlName="matchJson"></textarea>
        </mat-form-field>

        <button mat-flat-button color="primary" type="submit" [disabled]="loading">
          <mat-icon>description</mat-icon> Générer
        </button>
        <mat-progress-bar *ngIf="loading" mode="indeterminate"></mat-progress-bar>
      </form>

      <div *ngIf="result" class="result">
        <h4>Rapport</h4>
        <pre>{{ result | json }}</pre>
      </div>
      <div *ngIf="error" class="error">{{ error }}</div>
    </mat-card>
  `,
  styles: [`
    .header { display:flex; align-items:center; justify-content:space-between; }
    mat-form-field { width:100%; }
    pre { background:#0d1117; color:#e6edf3; padding:12px; border-radius:8px; overflow:auto; }
    .error { color:#c62828; margin-top:8px; }
  `]
})
export class ReportComponent {
  form: FormGroup;
  loading = false;
  result: any = null;
  error = '';

  constructor(private fb: FormBuilder, private api: AiService, private snack: MatSnackBar) {
    this.form = this.fb.group({
      candidateJson: [JSON.stringify({
        id: 1,
        nom: "Laurent",
        prenom: "Sophie",
        competences: ["Java", "Spring Boot", "Microservices", "Docker"],
        description: "Développeuse expérimentée avec 4 ans d'expérience"
      }, null, 2)],
      offreJson: [JSON.stringify({
        id: 1,
        titre: "Développeur Java Backend",
        description: "Poste de développeur backend Java Spring Boot"
      }, null, 2)],
      matchJson: [JSON.stringify({
        match_score: 0.85,
        overall_score: 0.82
      }, null, 2)]
    });
  }

  submit() {
    this.error = '';
    let candidate, offre, match;
    try {
      candidate = JSON.parse(this.form.value.candidateJson);
      offre = JSON.parse(this.form.value.offreJson);
      match = JSON.parse(this.form.value.matchJson);
    } catch {
      this.snack.open('JSON invalide', 'OK', { duration: 3000 });
      return;
    }

    this.loading = true;
    this.api.generateReport({ candidate_profile: candidate, offre, match_data: match }).subscribe({
      next: (res) => this.result = res,
      error: (err) => this.error = err?.message || 'Erreur',
      complete: () => this.loading = false
    });
  }
}

