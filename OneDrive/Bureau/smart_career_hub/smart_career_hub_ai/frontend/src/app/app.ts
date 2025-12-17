import { Component, signal } from '@angular/core';
import { RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';
import { MatSidenavModule } from '@angular/material/sidenav';
import { MatToolbarModule } from '@angular/material/toolbar';
import { MatListModule } from '@angular/material/list';
import { MatIconModule } from '@angular/material/icon';
import { MatButtonModule } from '@angular/material/button';

interface NavItem {
  label: string;
  icon: string;
  path: string;
}

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [
    RouterOutlet,
    RouterLink,
    RouterLinkActive,
    MatSidenavModule,
    MatToolbarModule,
    MatListModule,
    MatIconModule,
    MatButtonModule
  ],
  templateUrl: './app.html',
  styleUrl: './app.scss'
})
export class App {
  title = signal('Smart Career Hub');

  navItems: NavItem[] = [
    { label: 'Dashboard', icon: 'dashboard', path: '/' },
    { label: 'Health', icon: 'favorite', path: '/health' },
    { label: 'Matching', icon: 'group', path: '/matching' },
    { label: 'Profil', icon: 'assignment_ind', path: '/profile' },
    { label: 'Fraude', icon: 'warning', path: '/fraud' },
    { label: 'Rapport', icon: 'description', path: '/report' },
    { label: 'Compétences', icon: 'insights', path: '/skills' },
    { label: 'Validation', icon: 'verified', path: '/validate' },
    { label: 'Batch', icon: 'dataset', path: '/batch' }
  ];
}
