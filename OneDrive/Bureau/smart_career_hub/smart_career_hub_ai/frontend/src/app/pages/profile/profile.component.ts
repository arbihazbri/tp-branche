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
  selector: 'app-profile',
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
          <h2>Analyse de profil</h2>
          <p>Évalue un candidat par rapport aux exigences d'une offre.</p>
        </div>
        <button mat-stroked-button color="primary" (click)="reset()">Réinitialiser</button>
      </div>

      <form [formGroup]="form" (ngSubmit)="submit()">
        <div class="section">
          <h3>Candidat</h3>
          <mat-form-field appearance="outline">
            <mat-label>Nom</mat-label>
            <input matInput formControlName="nom">
          </mat-form-field>
          <mat-form-field appearance="outline">
            <mat-label>Prénom</mat-label>
            <input matInput formControlName="prenom">
          </mat-form-field>
          <mat-form-field appearance="outline">
            <mat-label>Compétences (comma)</mat-label>
            <input matInput formControlName="competences">
          </mat-form-field>
          <mat-form-field appearance="outline">
            <mat-label>Description</mat-label>
            <textarea matInput rows="3" formControlName="description"></textarea>
          </mat-form-field>
        </div>

        <div class="section">
          <h3>Offre</h3>
          <mat-form-field appearance="outline">
            <mat-label>Titre</mat-label>
            <input matInput formControlName="offre_titre">
          </mat-form-field>
          <mat-form-field appearance="outline">
            <mat-label>Description</mat-label>
            <textarea matInput rows="3" formControlName="offre_description"></textarea>
          </mat-form-field>
        </div>

        <button mat-flat-button color="primary" type="submit" [disabled]="loading">
          <mat-icon>insights</mat-icon> Analyser
        </button>
        <mat-progress-bar *ngIf="loading" mode="indeterminate"></mat-progress-bar>
      </form>

      <div *ngIf="result" class="result">
        <h4>Résultat</h4>
        <pre>{{ result | json }}</pre>
      </div>
    </mat-card>
  `,
  styles: [`
    .header { display:flex; align-items:center; justify-content:space-between; }
    .section { margin-top:12px; }
    mat-form-field { width:100%; }
    pre { background:#0d1117; color:#e6edf3; padding:12px; border-radius:8px; overflow:auto; }
  `]
})
export class ProfileComponent {
  form: FormGroup;
  loading = false;
  result: any = null;

  constructor(private fb: FormBuilder, private api: AiService, private snack: MatSnackBar) {
    this.form = this.fb.group({
      nom: ['Dupont'],
      prenom: ['Jean'],
      competences: ['Java, Spring Boot, Docker'],
      description: ["Développeur backend expérimenté avec 5 ans d'expérience en microservices"],
      offre_titre: ['Dev Java'],
      offre_description: ['Poste nécessitant Java Spring Boot et expérience cloud']
    });
  }

  reset() {
    this.result = null;
  }

  submit() {
    const raw = this.form.value;
    const payload = {
      candidate_profile: {
        nom: raw.nom,
        prenom: raw.prenom,
        competences: raw.competences.split(',').map((s: string) => s.trim()).filter(Boolean),
        description: raw.description
      },
      offre_requirements: {
        titre: raw.offre_titre,
        description: raw.offre_description
      }
    };

    this.loading = true;
    this.api.analyzeProfile(payload).subscribe({
      next: (res) => this.result = res,
      error: (err) => this.snack.open(err?.message || 'Erreur', 'Fermer', { duration: 4000 }),
      complete: () => this.loading = false
    });
  }
}

