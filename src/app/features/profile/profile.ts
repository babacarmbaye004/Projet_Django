import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterLink } from '@angular/router';
import { ReactiveFormsModule, FormBuilder, FormGroup, Validators } from '@angular/forms';
import { ProfileService } from '../../core/services/profile.service';
import { NavbarComponent } from '../../shared/components/navbar/navbar';
import { User } from '../../core/models/user.model';
import { AuthService } from '../../core/services/auth.service';

@Component({
  selector: 'app-profile',
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule, NavbarComponent, RouterLink],
  templateUrl: './profile.html',
  styles: ``
})
export class ProfileComponent implements OnInit {
  user: User | null = null;
  profileForm: FormGroup;
  isLoading = true;
  isSaving = false;
  successMessage = '';
  errorMessage = '';

  constructor(
    private profileService: ProfileService,
    private authService: AuthService,
    private fb: FormBuilder,
    private cdr: ChangeDetectorRef
  ) {
    this.profileForm = this.fb.group({
      username: [{ value: '', disabled: true }], // Username n'est pas modifiable
      email: ['', [Validators.email]],
      password: ['', [Validators.minLength(6)]],
      profile: this.fb.group({
        bio: ['']
      })
    });
  }

  ngOnInit(): void {
    this.loadProfile();
  }

  loadProfile(): void {
    this.profileService.getProfile().subscribe({
      next: (userData) => {
        this.user = userData;
        this.profileForm.patchValue({
          username: userData.username,
          email: userData.email || '',
          profile: {
            bio: userData.profile?.bio || ''
          }
        });
        this.isLoading = false;
        this.cdr.detectChanges();
      },
      error: (err) => {
        this.errorMessage = 'Erreur lors du chargement du profil.';
        this.isLoading = false;
        this.cdr.detectChanges();
      }
    });
  }

  onSubmit(): void {
    if (this.profileForm.invalid) return;

    this.isSaving = true;
    this.successMessage = '';
    this.errorMessage = '';

    // Préparer les données
    const formValues = this.profileForm.getRawValue();
    const dataToSend: any = {
      email: formValues.email,
      profile: {
        bio: formValues.profile.bio
      }
    };

    // N'ajouter le mot de passe que s'il est renseigné
    if (formValues.password) {
      dataToSend.password = formValues.password;
    }

    this.profileService.updateProfile(dataToSend).subscribe({
      next: (updatedUser) => {
        this.user = updatedUser;
        this.authService.loadCurrentUser(); // Mettre à jour dans le BehaviorSubject global
        this.successMessage = 'Profil mis à jour avec succès !';
        this.profileForm.get('password')?.setValue(''); // Vider le champ mot de passe
        this.isSaving = false;
        this.cdr.detectChanges();
        setTimeout(() => this.successMessage = '', 3000);
      },
      error: () => {
        this.errorMessage = 'Une erreur est survenue lors de la mise à jour.';
        this.isSaving = false;
        this.cdr.detectChanges();
      }
    });
  }

  onFileSelected(event: Event): void {
    const input = event.target as HTMLInputElement;
    if (input.files && input.files.length > 0) {
      const file = input.files[0];
      
      // Upload de l'avatar géré directement
      this.isSaving = true;
      this.profileService.updateAvatar(file).subscribe({
        next: (updatedUser) => {
          this.user = updatedUser;
          this.authService.loadCurrentUser();
          this.successMessage = 'Avatar mis à jour !';
          this.isSaving = false;
          this.cdr.detectChanges();
          setTimeout(() => this.successMessage = '', 3000);
        },
        error: () => {
          this.errorMessage = 'Erreur lors du téléchargement de l\'avatar.';
          this.isSaving = false;
          this.cdr.detectChanges();
        }
      });
    }
  }

  getMediaUrl(path: string | null | undefined): string {
    if (!path) return '';
    if (path.startsWith('http')) return path;
    if (path.startsWith('/media/')) return `http://127.0.0.1:8000${path}`;
    return `http://127.0.0.1:8000/media/${path}`;
  }
}
