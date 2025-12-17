import { Routes } from '@angular/router';
import { DashboardComponent } from './pages/dashboard/dashboard.component';
import { HealthComponent } from './pages/health/health.component';
import { MatchingComponent } from './pages/matching/matching.component';
import { ProfileComponent } from './pages/profile/profile.component';
import { FraudComponent } from './pages/fraud/fraud.component';
import { ReportComponent } from './pages/report/report.component';
import { SkillsComponent } from './pages/skills/skills.component';
import { ValidateComponent } from './pages/validate/validate.component';
import { BatchComponent } from './pages/batch/batch.component';

export const routes: Routes = [
  { path: '', component: DashboardComponent },
  { path: 'health', component: HealthComponent },
  { path: 'matching', component: MatchingComponent },
  { path: 'profile', component: ProfileComponent },
  { path: 'fraud', component: FraudComponent },
  { path: 'report', component: ReportComponent },
  { path: 'skills', component: SkillsComponent },
  { path: 'validate', component: ValidateComponent },
  { path: 'batch', component: BatchComponent },
  { path: '**', redirectTo: '' }
];
