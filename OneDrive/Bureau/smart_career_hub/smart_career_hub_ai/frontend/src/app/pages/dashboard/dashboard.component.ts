import { Component } from '@angular/core';
import { RouterLink } from '@angular/router';
import { MatCardModule } from '@angular/material/card';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [RouterLink, MatCardModule, MatButtonModule, MatIconModule],
  template: `
    <div class="grid">
      <mat-card class="hero">
        <div>
          <h2>Dashboard Recruteur - Smart Career Hub</h2>
          <p>Suivez vos recrutements et pilotez toutes les fonctionnalités IA.</p>
          <div class="actions">
            <a mat-flat-button color="primary" routerLink="/health">Health check</a>
            <a mat-stroked-button color="accent" routerLink="/matching">Matching candidats</a>
          </div>
        </div>
        <mat-icon>analytics</mat-icon>
      </mat-card>

      <mat-card class="panel">
        <h3>Matching & Profil</h3>
        <div class="chips">
          <a mat-stroked-button routerLink="/matching"><mat-icon>group</mat-icon>Matching</a>
          <a mat-stroked-button routerLink="/profile"><mat-icon>assignment_ind</mat-icon>Profil</a>
          <a mat-stroked-button routerLink="/report"><mat-icon>description</mat-icon>Rapport</a>
        </div>
      </mat-card>

      <mat-card class="panel">
        <h3>Qualité & Risques</h3>
        <div class="chips">
          <a mat-stroked-button routerLink="/fraud"><mat-icon>warning</mat-icon>Fraude</a>
          <a mat-stroked-button routerLink="/skills"><mat-icon>insights</mat-icon>Compétences</a>
          <a mat-stroked-button routerLink="/validate"><mat-icon>verified</mat-icon>Validation</a>
        </div>
      </mat-card>

      <mat-card class="panel">
        <h3>Batch & Automatisation</h3>
        <div class="chips">
          <a mat-stroked-button routerLink="/batch"><mat-icon>dataset</mat-icon>Analyse par lot</a>
        </div>
      </mat-card>
    </div>
  `,
  styles: [`
    .grid {
      display: grid;
      gap: 16px;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    }
    .hero {
      display: flex;
      justify-content: space-between;
      align-items: center;
      background: linear-gradient(135deg, #e3f2fd, #bbdefb);
      color: #0d47a1;
    }
    .hero mat-icon { font-size: 48px; height: 48px; width: 48px; color: #1976d2; }
    .hero h2 { margin: 0 0 4px; }
    .hero p { margin: 0 0 12px; opacity: 0.9; }
    .actions a { margin-right: 8px; }
    .panel {
      background: #fafafa;
    }
    .panel h3 { margin-top: 0; color: #1e3a8a; }
    .chips a { margin: 6px 6px 0 0; }
  `]
})
export class DashboardComponent {}

