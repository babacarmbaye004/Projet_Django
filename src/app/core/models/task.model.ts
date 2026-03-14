export type TaskStatus = 'TODO' | 'IN_PROGRESS' | 'DONE';

export interface Task {
  id: number;
  project: number;
  assigned_to: number | null;
  assigned_to_username: string | null;
  title: string;
  description: string;
  status: TaskStatus;
  deadline: string | null;
  created_at: string;
}