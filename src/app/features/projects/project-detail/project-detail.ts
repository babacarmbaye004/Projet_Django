import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ActivatedRoute } from '@angular/router';
import { ReactiveFormsModule, FormBuilder, FormGroup, Validators } from '@angular/forms';
import { NavbarComponent } from '../../../shared/components/navbar/navbar';
import { ProjectService } from '../../../core/services/project.service';
import { TaskService } from '../../../core/services/task.service';
import { AuthService } from '../../../core/services/auth.service';
import { Project } from '../../../core/models/project.model';
import { Task } from '../../../core/models/task.model';
import { User } from '../../../core/models/user.model';

@Component({
  selector: 'app-project-detail',
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule, NavbarComponent],
  templateUrl: './project-detail.html',
  styles: []
})
export class ProjectDetailComponent implements OnInit {

  project: Project | null = null;
  tasks: Task[] = [];
  currentUser: User | null = null;
  isLoading = true;

  // Contrôle affichage formulaires
  showTaskForm = false;
  showMemberForm = false;
  errorMessage = '';

  // Formulaire nouvelle tâche
  taskForm: FormGroup;

  // Formulaire ajout membre
  memberForm: FormGroup;

  constructor(
    private route: ActivatedRoute,
    private projectService: ProjectService,
    private taskService: TaskService,
    private authService: AuthService,
    private fb: FormBuilder,
    private cdr: ChangeDetectorRef // <-- Ajout
  ) {
    this.taskForm = this.fb.group({
      title: ['', Validators.required],
      description: [''],
      status: ['TODO'],
      deadline: [''],
      assigned_to: [null]
    });

    this.memberForm = this.fb.group({
      username: ['', Validators.required]
    });
  }

  ngOnInit(): void {
    // Récupérer l'id du projet depuis l'URL
    const id = Number(this.route.snapshot.paramMap.get('id'));

    this.authService.currentUser$.subscribe(user => {
      this.currentUser = user;
      this.cdr.detectChanges(); // <-- Forcer l'affichage
    });

    this.loadProject(id);
  }

  loadProject(id: number): void {
    this.isLoading = true;
    this.projectService.getProject(id).subscribe({
      next: (res: any) => {
        console.log('API response (project detail):', res);
        // Le détail d'un projet n'est généralement pas paginé, mais par précaution :
        this.project = res.results ? res.results : res;
        this.isLoading = false;
        this.cdr.detectChanges(); // <-- Forcer l'affichage
        this.loadTasks(id);
      },
      error: (err) => {
        console.error('Erreur chargement projet:', err);
        this.errorMessage = "Impossible de charger le projet. Droit insuffisant ou erreur réseau.";
        this.isLoading = false;
        this.project = null;
        this.cdr.detectChanges(); // <-- Forcer l'affichage
      }
    });
  }

  loadTasks(projectId: number): void {
    this.taskService.getTasksByProject(projectId).subscribe({
      next: (res: any) => {
        console.log('API response (tasks):', res);
        if (res && res.results) {
          this.tasks = res.results;
        } else if (Array.isArray(res)) {
           this.tasks = res;
        } else {
           this.tasks = [];
        }
        this.cdr.detectChanges(); // <-- Forcer l'affichage
      },
      error: (err) => {
        console.error('Erreur tâches :', err);
        this.tasks = [];
        this.cdr.detectChanges(); // <-- Forcer l'affichage
      }
    });
  }

  // Propriété pour le filtre
  selectedMember: number | null = null;

  // Filtrer les tâches par statut et par membre
  getTasksByStatus(status: string): Task[] {
    let filteredTasks = this.tasks.filter(t => t.status === status);
    if (this.selectedMember !== null) {
      // Attention: certains backends renvoient un objet `assigned_to`, d'autres juste l'ID. 
      // On s'assure de matcher l'ID.
      filteredTasks = filteredTasks.filter(t => t.assigned_to === this.selectedMember);
    }
    return filteredTasks;
  }

  // Vérifier si l'utilisateur est owner
  isOwner(): boolean {
    return this.project?.owner?.id === this.currentUser?.id;
  }

  // Créer une tâche
  createTask(): void {
    if (this.taskForm.invalid || !this.project) return;

    const data = {
      ...this.taskForm.value,
      project: this.project.id,
      assigned_to: this.taskForm.value.assigned_to || null,
      deadline: this.taskForm.value.deadline || null,
    };

    this.taskService.createTask(data).subscribe({
      next: () => {
        this.showTaskForm = false;
        this.taskForm.reset({ status: 'TODO' });
        this.loadTasks(this.project!.id);
      },
      error: (err) => {
        this.errorMessage = err.error?.assigned_to?.[0]
          || 'Erreur lors de la création de la tâche.';
      }
    });
  }

  // Changer le statut d'une tâche
  changeStatus(task: Task, newStatus: string): void {
    this.taskService.updateTask(task.id, { status: newStatus as any }).subscribe({
      next: () => this.loadTasks(this.project!.id)
    });
  }

  // Ajouter un membre
  addMember(): void {
    if (this.memberForm.invalid || !this.project) return;

    this.projectService.addMember(
      this.project.id,
      this.memberForm.value.username
    ).subscribe({
      next: () => {
        this.showMemberForm = false;
        this.memberForm.reset();
        this.loadProject(this.project!.id);
      },
      error: () => {
        this.errorMessage = 'Utilisateur introuvable ou déjà membre.';
      }
    });
  }

  // Tous les membres (owner + membres)
  getAllMembers() {
    if (!this.project) return [];
    return [
      { user: this.project.owner, role: 'Owner' },
      ...this.project.members.map(m => ({ user: m.user, role: 'Membre' }))
    ];
  }
}