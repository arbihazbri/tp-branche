import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormArray, FormBuilder, FormControl, FormGroup, ReactiveFormsModule, Validators } from '@angular/forms';
import { MatCardModule } from '@angular/material/card';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatInputModule } from '@angular/material/input';
import { MatButtonModule } from '@angular/material/button';
import { MatProgressBarModule } from '@angular/material/progress-bar';
import { MatIconModule } from '@angular/material/icon';
import { MatSnackBar, MatSnackBarModule } from '@angular/material/snack-bar';
import { AiService } from '../../services/ai.service';

@Component({
  selector: 'app-matching',
  standalone: true,
  imports: [
    CommonModule,
    ReactiveFormsModule,
    MatCardModule,
    MatFormFieldModule,
    MatInputModule,
    MatButtonModule,
    MatProgressBarModule,
    MatIconModule,
    MatSnackBarModule
  ],
  template: `
    <mat-card>
      <div class="header">
        <div>
          <h2>Matching de candidats</h2>
          <p>Compare une offre et une liste de candidats.</p>
        </div>
        <button mat-stroked-button color="primary" (click)="addCandidate()">
          <mat-icon>person_add</mat-icon> Ajouter un candidat
        </button>
      </div>

      <form [formGroup]="form" (ngSubmit)="submit()">
        <div class="section">
          <h3>Offre</h3>
          <mat-form-field appearance="outline">
            <mat-label>Titre</mat-label>
            <input matInput formControlName="titre">
          </mat-form-field>
          <mat-form-field appearance="outline">
            <mat-label>Description</mat-label>
            <textarea matInput formControlName="description" rows="4"></textarea>
          </mat-form-field>
        </div>

        <div class="section">
          <h3>Candidats</h3>
          <div class="candidate" *ngFor="let c of candidates.controls; let i = index" [formGroup]="c">
            <div class="row">
              <mat-form-field appearance="outline">
                <mat-label>Nom</mat-label>
                <input matInput formControlName="nom">
              </mat-form-field>
              <mat-form-field appearance="outline">
                <mat-label>Prénom</mat-label>
                <input matInput formControlName="prenom">
              </mat-form-field>
              <mat-form-field appearance="outline">
                <mat-label>Compétences (séparées par des virgules)</mat-label>
                <input matInput formControlName="competences">
              </mat-form-field>
            </div>
          </div>
        </div>

        <button mat-flat-button color="primary" type="submit" [disabled]="loading">
          <mat-icon>play_arrow</mat-icon> Lancer le matching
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
    .candidate { margin-bottom:12px; padding:12px; border:1px solid rgba(0,0,0,0.08); border-radius:8px; }
    .row { display:grid; grid-template-columns: repeat(auto-fit, minmax(220px,1fr)); gap:12px; }
    pre { background:#0d1117; color:#e6edf3; padding:12px; border-radius:8px; overflow:auto; }
  `]
})
export class MatchingComponent {
  loading = false;
  result: any = null;
  form: FormGroup<{
    titre: FormControl<string>;
    description: FormControl<string>;
    candidates: FormArray<FormGroup>;
  }>;

  constructor(private fb: FormBuilder, private api: AiService, private snack: MatSnackBar) {
    this.form = this.fb.nonNullable.group({
      titre: this.fb.control('Developpeur Senior Java Spring Boot', { nonNullable: true }),
      description: this.fb.control('Poste senior necessitant Java, Spring Boot, Docker, Kubernetes et AWS.', { nonNullable: true }),
      candidates: this.fb.array<FormGroup>([
        this.buildCandidate('Jean', 'Expert', 'Java, Spring Boot, Docker, Kubernetes, AWS')
      ])
    });
  }

  get candidates(): FormArray<FormGroup> {
    return this.form.get('candidates') as FormArray<FormGroup>;
  }

  buildCandidate(nom: string, prenom: string, competences: string): FormGroup {
    return this.fb.group({
      nom: this.fb.control(nom, { nonNullable: true, validators: [Validators.required] }),
      prenom: this.fb.control(prenom, { nonNullable: true, validators: [Validators.required] }),
      competences: this.fb.control(competences)
    });
  }

  addCandidate() {
    this.candidates.push(this.buildCandidate('', '', ''));
  }

  submit() {
    if (this.form.invalid) {
      this.snack.open('Complétez les champs obligatoires', 'OK', { duration: 3000 });
      return;
    }
    const raw = this.form.value;
    const candidates = raw.candidates ?? [];
    const payload = {
      offre: { titre: raw.titre, description: raw.description },
      candidates: candidates.map((c: any, idx: number) => ({
        id: idx + 1,
        nom: c.nom,
        prenom: c.prenom,
        competences: (c.competences || '').split(',').map((s: string) => s.trim()).filter(Boolean)
      }))
    };

    this.loading = true;
    this.api.matchCandidates(payload).subscribe({
      next: (res) => this.result = res,
      error: (err) => this.snack.open(err?.message || 'Erreur', 'Fermer', { duration: 4000 }),
      complete: () => this.loading = false
    });
  }
}

