const API_BASE = import.meta.env.PUBLIC_API_URL ?? 'http://127.0.0.1:8000/api';

export class ApiError extends Error {
	status: number;

	constructor(status: number, message: string) {
		super(message);
		this.status = status;
	}
}

function authHeaders(): HeadersInit {
	if (typeof localStorage === 'undefined') return {};
	const token = localStorage.getItem('camdeep_token');
	return token ? { Authorization: `Bearer ${token}` } : {};
}

async function parse(response: Response) {
	const text = await response.text();
	const data = text ? JSON.parse(text) : null;
	if (!response.ok) {
		const detail = data?.detail;
		const message = typeof detail === 'string' ? detail : 'Request failed';
		throw new ApiError(response.status, message);
	}
	return data;
}

export async function apiGet<T>(path: string, fetcher: typeof fetch = fetch): Promise<T> {
	const response = await fetcher(`${API_BASE}${path}`, {
		headers: { Accept: 'application/json', ...authHeaders() }
	});
	return parse(response);
}

export async function apiSend<T>(path: string, method: string, body?: unknown): Promise<T> {
	const response = await fetch(`${API_BASE}${path}`, {
		method,
		headers: {
			Accept: 'application/json',
			'Content-Type': 'application/json',
			...authHeaders()
		},
		body: body ? JSON.stringify(body) : undefined
	});
	return parse(response);
}

export function mediaUrl(path: string | null | undefined): string | null {
	if (!path) return null;
	if (path.startsWith('http')) return path;
	return `http://127.0.0.1:8000${path}`;
}
