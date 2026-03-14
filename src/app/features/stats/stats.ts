import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { NavbarComponent } from '../../shared/components/navbar/navbar';
import { StatsService } from '../../core/services/stats.service';
import { AuthService } from '../../core/services/auth.service';
import { User } from '../../core/models/user.model';

@Component({
  selector: 'app-stats',
  standalone: true,
  imports: [CommonModule, NavbarComponent, FormsModule],
  templateUrl: './stats.html',
  styles: ``
})
export class StatsComponent implements OnInit {
  currentUser: User | null = null;
  statsData: any = null;
  statsHistory: any[] = [];
  primesHistory: any[] = [];
  
  isLoading = true;
  isComputing = false;
  errorMessage = '';
  
  selectedYear: number = 2026;
  selectedQuarter: number | null = null;

  constructor(
    private statsService: StatsService,
    private authService: AuthService,
    private cdr: ChangeDetectorRef
  ) {}

  ngOnInit(): void {
    this.authService.currentUser$.subscribe(user => {
      this.currentUser = user;
      if (user) {
        if (user.profile?.role === 'PROF') {
          this.loadHistory();
        } else {
          this.errorMessage = "Accès refusé. Cette page est réservée aux professeurs.";
          this.isLoading = false;
          this.cdr.detectChanges();
        }
      }
    });
  }

  loadHistory(): void {
    this.isLoading = true;
    this.statsService.getStatsHistory().subscribe({
      next: (history: any) => {
        // DRF might return paginated results
        this.statsHistory = history.results || history;
        // The first one is often the most recent "current" stat
        if (this.statsHistory.length > 0) {
          this.statsData = this.statsHistory[0];
        }
        this.loadPrimes();
      },
      error: () => {
        this.errorMessage = "Impossible de récupérer l'historique des statistiques.";
        this.isLoading = false;
        this.cdr.detectChanges();
      }
    });
  }

  loadPrimes(): void {
    this.statsService.getPrimesHistory().subscribe({
      next: (history: any) => {
        this.primesHistory = history.results || history;
        this.isLoading = false;
        this.cdr.detectChanges();
      },
      error: () => {
        this.isLoading = false;
        this.cdr.detectChanges();
      }
    });
  }

  onCompute(): void {
    this.isComputing = true;
    this.errorMessage = '';
    
    this.statsService.computeStats(this.selectedYear, this.selectedQuarter || undefined).subscribe({
      next: (data) => {
        this.statsData = data;
        // Après le calcul des stats, on évalue la prime pour l'année
        this.onEvaluatePrime();
      },
      error: () => {
        this.errorMessage = "Erreur lors du calcul des statistiques.";
        this.isComputing = false;
        this.cdr.detectChanges();
      }
    });
  }

  onEvaluatePrime(): void {
    this.statsService.evaluatePrime(this.selectedYear).subscribe({
      next: () => {
        this.isComputing = false;
        this.loadHistory(); // Recharger tout pour mettre à jour les tableaux
      },
      error: () => {
        this.errorMessage = "Statistiques calculées, mais erreur lors de l'évaluation de la prime.";
        this.isComputing = false;
        this.cdr.detectChanges();
      }
    });
  }

  setQuarter(q: number | null) {
    this.selectedQuarter = q;
  }
}
