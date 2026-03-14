import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Project } from '../models/project.model';

@Injectable({
  providedIn: 'root'
})
export class ProjectService {

  private apiUrl = 'http://127.0.0.1:8000/api/projects';

  constructor(private http: HttpClient) {}

  // Récupérer tous les projets
  getProjects(): Observable<Project[]> {
    return this.http.get<Project[]>(`${this.apiUrl}/`);
  }

  // Récupérer un projet par id
  getProject(id: number): Observable<Project> {
    return this.http.get<Project>(`${this.apiUrl}/${id}/`);
  }

  // Créer un projet
  createProject(data: { name: string; description: string }): Observable<Project> {
    return this.http.post<Project>(`${this.apiUrl}/`, data);
  }

  // Ajouter un membre
  addMember(projectId: number, username: string): Observable<any> {
    return this.http.post(`${this.apiUrl}/${projectId}/add_member/`, { username });
  }
}