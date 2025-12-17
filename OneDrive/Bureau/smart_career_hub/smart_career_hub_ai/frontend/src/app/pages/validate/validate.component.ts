import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormBuilder, FormGroup, ReactiveFormsModule } from '@angular/forms';
import { MatCardModule } from '@angular/material/card';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatInputModule } from '@angular/material/input';
import { MatSelectModule } from '@angular/material/select';
import { MatButtonModule } from '@angular/material/button';
import { MatProgressBarModule } from '@angular/material/progress-bar';
import { MatSnackBar, MatSnackBarModule } from '@angular/material/snack-bar';
import { MatIconModule } from '@angular/material/icon';
import { AiService } from '../../services/ai.service';

@Component({
  selector: 'app-validate',
  standalone: true,
  imports: [
    CommonModule,
    ReactiveFormsModule,
    MatCardModule,
    MatFormFieldModule,
    MatInputModule,
    MatSelectModule,
    MatButtonModule,
    MatProgressBarModule,
    MatSnackBarModule,
    MatIconModule
  ],
  template: `
    <mat-card>
      <h2>Validation des données</h2>
      <form [formGroup]="form" (ngSubmit)="submit()">
        <mat-form-field appearance="outline">
          <mat-label>Type</mat-label>
          <mat-select formControlName="type">
            <mat-option value="candidate">Candidat</mat-option>
            <mat-option value="offre">Offre</mat-option>
          </mat-select>
        </mat-form-field>

        <mat-form-field appearance="outline">
          <mat-label>Données (JSON)</mat-label>
          <textarea matInput rows="6" formControlName="dataJson"></textarea>
        </mat-form-field>

        <button mat-flat-button color="primary" type="submit" [disabled]="loading">
          <mat-icon>rule</mat-icon> Valider
        </button>
        <mat-progress-bar *ngIf="loading" mode="indeterminate"></mat-progress-bar>
      </form>

      <div *ngIf="result" class="result">
        <h4>Résultat</h4>
        <pre>{{ result | json }}</pre>
      </div>
      <div *ngIf="error" class="error">{{ error }}</div>
    </mat-card>
  `,
  styles: [`
    mat-form-field { width:100%; margin-bottom:12px; }
    pre { background:#0d1117; color:#e6edf3; padding:12px; border-radius:8px; overflow:auto; }
    .error { color:#c62828; margin-top:8px; }
  `]
})
export class ValidateComponent {
  form: FormGroup;
  loading = false;
  result: any = null;
  error = '';

  constructor(private fb: FormBuilder, private api: AiService, private snack: MatSnackBar) {
    this.form = this.fb.group({
      type: ['candidate'],
      dataJson: [JSON.stringify({
        nom: "Dupont",
        prenom: "Jean",
        email: "jean.dupont@example.com",
        competences: ["Java", "Spring Boot"]
      }, null, 2)]
    });
  }

  submit() {
    this.error = '';
    let data;
    try {
      data = JSON.parse(this.form.value.dataJson);
    } catch {
      this.snack.open('JSON invalide', 'OK', { duration: 3000 });
      return;
    }
    const payload = { type: this.form.value.type, data };
    this.loading = true;
    this.api.validateData(payload).subscribe({
      next: (res) => this.result = res,
      error: (err) => this.error = err?.message || 'Erreur',
      complete: () => this.loading = false
    });
  }
}

