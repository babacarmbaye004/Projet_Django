import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class StatsService {
  private statsUrl = 'http://127.0.0.1:8000/api/stats/';
  private primesUrl = 'http://127.0.0.1:8000/api/primes/';

  constructor(private http: HttpClient) {}

  // Récupérer l'historique des stats
  getStatsHistory(): Observable<any[]> {
    return this.http.get<any[]>(this.statsUrl);
  }

  // Lancer le calcul des stats
  computeStats(year: number = 2026, quarter?: number): Observable<any> {
    return this.http.post<any>(`${this.statsUrl}compute/`, { year, quarter });
  }

  // Récupérer l'historique des primes
  getPrimesHistory(): Observable<any[]> {
    return this.http.get<any[]>(this.primesUrl);
  }

  // Lancer l'évaluation d'une prime
  evaluatePrime(year: number = 2026): Observable<any> {
    return this.http.post<any>(`${this.primesUrl}evaluate/`, { year });
  }
}
