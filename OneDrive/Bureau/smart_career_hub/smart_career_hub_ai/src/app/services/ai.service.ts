import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { firstValueFrom } from 'rxjs';
import { environment } from '../../environments/environment';

@Injectable({ providedIn: 'root' })
export class AiService {
  private readonly http = inject(HttpClient);
  private readonly base = environment.apiBase;

  health() {
    return this.http.get(`${this.base}/health`);
  }

  matchCandidates(payload: any) {
    return this.http.post(`${this.base}/match-candidates`, payload);
  }

  analyzeProfile(payload: any) {
    return this.http.post(`${this.base}/analyze-profile`, payload);
  }

  detectFraud(payload: any) {
    return this.http.post(`${this.base}/detect-fraud`, payload);
  }

  generateReport(payload: any) {
    return this.http.post(`${this.base}/generate-report`, payload);
  }

  analyzeSkills(payload: any) {
    return this.http.post(`${this.base}/analyze-skills`, payload);
  }

  validateData(payload: any) {
    return this.http.post(`${this.base}/validate-data`, payload);
  }

  batchAnalysis(payload: any) {
    return this.http.post(`${this.base}/batch-analysis`, payload);
  }

  /**
   * Helper to get data as a Promise (useful in components with async/await).
   */
  async toPromise<T>(obs: any): Promise<T> {
    return firstValueFrom(obs);
  }
}

