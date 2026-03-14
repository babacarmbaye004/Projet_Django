import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterLink } from '@angular/router';
import { ReactiveFormsModule, FormBuilder, FormGroup, Validators } from '@angular/forms';
import { NavbarComponent } from '../../../shared/components/navbar/navbar';
import { ProjectService } from '../../../core/services/project.service';
import { AuthService } from '../../../core/services/auth.service';
import { Project } from '../../../core/models/project.model';
import { User } from '../../../core/models/user.model';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [CommonModule, RouterLink, ReactiveFormsModule, NavbarComponent],
  templateUrl: './dashboard.html',
  styles: []
})
export class DashboardComponent implements OnInit {

  projects: Project[] = [];
  currentUser: User | null = null;
  isLoading = true;
  showForm = false;
  errorMessage = '';

  // Formulaire création projet
  projectForm: FormGroup;

  constructor(
    private projectService: ProjectService,
    private authService: AuthService,
    private fb: FormBuilder,
    private cdr: ChangeDetectorRef  // <-- Ajout pour forcer la mise à jour UI
  ) {
    this.projectForm = this.fb.group({
      name: ['', Validators.required],
      description: ['']
    });
  }

  ngOnInit(): void {
    // Récupérer l'utilisateur courant
    this.authService.currentUser$.subscribe(user => {
      this.currentUser = user;
      this.cdr.detectChanges(); // <-- Rafraîchir l'interface
    });
    // Charger les projets
    this.loadProjects();
  }

  loadProjects(): void {
    this.isLoading = true;
    this.projectService.getProjects().subscribe({
      next: (res: any) => {
        console.log('API response (projects):', res); // Debug log
        // DRF Pagination renvoie souvent un objet contenant 'results'
        if (res && res.results) {
          this.projects = res.results;
        } else if (Array.isArray(res)) {
          this.projects = res;
        } else {
           this.projects = [];
        }
        this.isLoading = false;
        this.cdr.detectChanges(); // <-- Forcer l'affichage
      },
      error: (err) => {
        console.error('Erreur lors du chargement des projets:', err);
        this.isLoading = false;
        this.projects = []; // S'assurer que le tableau est vide en cas d'erreur
        this.cdr.detectChanges(); // <-- Forcer l'affichage
      }
    });
  }

  createProject(): void {
    if (this.projectForm.invalid) return;

    this.projectService.createProject(this.projectForm.value).subscribe({
      next: () => {
        this.showForm = false;
        this.projectForm.reset();
        this.loadProjects();  // Recharger la liste
      },
      error: () => {
        this.errorMessage = 'Erreur lors de la création du projet.';
      }
    });
  }

  // Vérifier si l'utilisateur est owner d'un projet
  isOwner(project: Project): boolean {
    return project.owner.id === this.currentUser?.id;
  }
}