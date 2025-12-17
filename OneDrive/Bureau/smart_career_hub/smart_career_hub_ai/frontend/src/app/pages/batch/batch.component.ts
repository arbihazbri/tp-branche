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
  selector: 'app-batch',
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
      <h2>Analyse par lot</h2>
      <p>Soumet plusieurs candidatures d'un coup.</p>
      <form [formGroup]="form" (ngSubmit)="submit()">
        <mat-form-field appearance="outline">
          <mat-label>Applications (JSON)</mat-label>
          <textarea matInput rows="8" formControlName="applicationsJson"></textarea>
        </mat-form-field>
        <button mat-flat-button color="primary" type="submit" [disabled]="loading">
          <mat-icon>queue_play_next</mat-icon> Lancer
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
    mat-form-field { width:100%; }
    pre { background:#0d1117; color:#e6edf3; padding:12px; border-radius:8px; overflow:auto; }
    .error { color:#c62828; margin-top:8px; }
  `]
})
export class BatchComponent {
  form: FormGroup;
  loading = false;
  result: any = null;
  error = '';

  constructor(private fb: FormBuilder, private api: AiService, private snack: MatSnackBar) {
    this.form = this.fb.group({
      applicationsJson: [JSON.stringify({
        applications: [
          {
            candidate_profile: { id: 1, nom: "C1" },
            offre: { id: 1 }
          }
        ]
      }, null, 2)]
    });
  }

  submit() {
    this.error = '';
    let data;
    try {
      data = JSON.parse(this.form.value.applicationsJson);
    } catch {
      this.snack.open('JSON invalide', 'OK', { duration: 3000 });
      return;
    }
    this.loading = true;
    this.api.batchAnalysis(data).subscribe({
      next: (res) => this.result = res,
      error: (err) => this.error = err?.message || 'Erreur',
      complete: () => this.loading = false
    });
  }
}

