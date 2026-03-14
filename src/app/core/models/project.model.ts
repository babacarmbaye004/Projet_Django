import { User } from './user.model';

export interface Member {
  id       : number;
  user     : User;
  role     : string;
  joined_at: string;  // ← manquait
}

export interface Project {
  id         : number;
  name       : string;
  description: string;
  owner      : User;
  members    : Member[];
  tasks_count: number;
  created_at : string;
  updated_at : string;  // ← manquait
}