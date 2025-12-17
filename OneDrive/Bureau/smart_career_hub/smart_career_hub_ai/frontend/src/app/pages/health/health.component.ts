import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { MatCardModule } from '@angular/material/card';
import { MatButtonModule } from '@angular/material/button';
import { MatProgressBarModule } from '@angular/material/progress-bar';
import { MatIconModule } from '@angular/material/icon';
import { AiService } from '../../services/ai.service';

@Component({
  selector: 'app-health',
  standalone: true,
  imports: [CommonModule, MatCardModule, MatButtonModule, MatProgressBarModule, MatIconModule],
  template: `
    <mat-card>
      <div class="header">
        <div>
          <h2>Health check</h2>
          <p>Vérifie l'état du service IA et des modèles chargés.</p>
        </div>
        <button mat-flat-button color="primary" (click)="check()" [disabled]="loading">
          <mat-icon>refresh</mat-icon>
          Lancer
        </button>
      </div>

      <mat-progress-bar *ngIf="loading" mode="indeterminate"></mat-progress-bar>

      <pre *ngIf="result">{{ result | json }}</pre>
      <div *ngIf="error" class="error">{{ error }}</div>
    </mat-card>
  `,
  styles: [`
    .header { display:flex; align-items:center; justify-content:space-between; }
    pre { background:#0d1117; color:#e6edf3; padding:12px; border-radius:8px; overflow:auto; }
    .error { color:#c62828; margin-top:8px; }
  `]
})
export class HealthComponent {
  loading = false;
  result: any = null;
  error = '';

  constructor(private api: AiService) {}

  check() {
    this.loading = true;
    this.error = '';
    this.api.health().subscribe({
      next: (res) => this.result = res,
      error: (err) => this.error = err?.message || 'Erreur',
      complete: () => this.loading = false
    });
  }
}

