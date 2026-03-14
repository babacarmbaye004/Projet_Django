import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { User } from '../models/user.model';

@Injectable({
  providedIn: 'root'
})
export class ProfileService {
  private apiUrl = 'http://127.0.0.1:8000/api/auth/me/';

  constructor(private http: HttpClient) {}

  getProfile(): Observable<User> {
    return this.http.get<User>(this.apiUrl);
  }

  updateProfile(data: any): Observable<User> {
    return this.http.patch<User>(this.apiUrl, data);
  }

  updateAvatar(file: File): Observable<User> {
    const formData = new FormData();
    formData.append('profile.avatar', file);
    return this.http.patch<User>(this.apiUrl, formData);
  }
}
