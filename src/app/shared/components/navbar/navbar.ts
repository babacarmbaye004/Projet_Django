import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterLink, Router } from '@angular/router';
import { AuthService } from '../../../core/services/auth.service';
import { User } from '../../../core/models/user.model';

@Component({
  selector: 'app-navbar',
  standalone: true,
  imports: [CommonModule, RouterLink],
  templateUrl: './navbar.html',
  styles: []
})
export class NavbarComponent implements OnInit {

  currentUser: User | null = null;
  isMenuOpen = false; // <-- Dropdown state

  constructor(
    private authService: AuthService,
    private router     : Router
  ) {}

  ngOnInit(): void {
    // S'abonner aux changements de l'utilisateur courant
    this.authService.currentUser$.subscribe(user => {
      this.currentUser = user;
    });
  }

  toggleMenu(): void {
    this.isMenuOpen = !this.isMenuOpen;
  }

  getMediaUrl(path: string | null | undefined): string {
    if (!path) return '';
    if (path.startsWith('http')) return path;
    if (path.startsWith('/media/')) return `http://127.0.0.1:8000${path}`;
    return `http://127.0.0.1:8000/media/${path}`;
  }

  logout(): void {
    this.authService.logout();
  }
}