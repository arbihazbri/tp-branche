import { Component, inject, signal } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { AiService } from './services/ai.service';

@Component({
  selector: 'app-root',
  imports: [RouterOutlet],
  templateUrl: './app.html',
  styleUrl: './app.scss'
})
export class App {
  protected readonly title = signal('smart-cfh-frontend');

  private readonly aiService = inject(AiService);

  protected readonly health = signal<string | null>(null);
  protected readonly loading = signal(false);
  protected readonly error = signal<string | null>(null);

  checkAiHealth() {
    this.loading.set(true);
    this.error.set(null);
    this.aiService.checkHealth().subscribe({
      next: (res) => {
        this.health.set(JSON.stringify(res, null, 2));
        this.loading.set(false);
      },
      error: (err) => {
        this.error.set(err.message ?? 'Erreur lors de l’appel AI health');
        this.loading.set(false);
      }
    });
  }
}
