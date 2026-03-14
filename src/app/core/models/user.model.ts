export interface Profile {
  role: 'ETU' | 'PROF';
  avatar: string | null;
  bio: string;
}

export interface User {
  id: number;
  username: string;
  email: string;
  profile: Profile;
}