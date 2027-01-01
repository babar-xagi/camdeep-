import { apiGet, apiSend } from './api';

export type User = {
	id: number;
	username: string;
	email: string;
	first_name: string;
	last_name: string;
	full_name: string;
	role: string;
	role_label: string;
	phone_number: string | null;
	bio: string | null;
	city: string | null;
	country: string | null;
};

const TOKEN_KEY = 'camdeep_token';
const USER_KEY = 'camdeep_user';

export function getToken(): string | null {
	if (typeof localStorage === 'undefined') return null;
	return localStorage.getItem(TOKEN_KEY);
}

export function getStoredUser(): User | null {
	if (typeof localStorage === 'undefined') return null;
	const raw = localStorage.getItem(USER_KEY);
	return raw ? (JSON.parse(raw) as User) : null;
}

export function saveSession(token: string, user: User) {
	localStorage.setItem(TOKEN_KEY, token);
	localStorage.setItem(USER_KEY, JSON.stringify(user));
}

export function clearSession() {
	localStorage.removeItem(TOKEN_KEY);
	localStorage.removeItem(USER_KEY);
}

export async function login(username: string, password: string) {
	const data = await apiSend<{ access_token: string; user: User }>('/auth/login', 'POST', {
		username,
		password
	});
	saveSession(data.access_token, data.user);
	return data.user;
}

export async function register(payload: Record<string, string>) {
	const data = await apiSend<{ access_token: string; user: User }>('/auth/register', 'POST', payload);
	saveSession(data.access_token, data.user);
	return data.user;
}

export async function fetchMe() {
	const user = await apiGet<User>('/auth/me');
	localStorage.setItem(USER_KEY, JSON.stringify(user));
	return user;
}
