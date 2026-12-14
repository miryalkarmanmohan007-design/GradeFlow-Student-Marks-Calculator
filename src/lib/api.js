const API_BASE = import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000/api';

export function getToken() {
  return localStorage.getItem('smc_token');
}

export async function apiRequest(path, options = {}) {
  const headers = { 'Content-Type': 'application/json', ...(options.headers || {}) };
  const token = getToken();
  if (token) headers.Authorization = `Bearer ${token}`;
  let response;
  try {
    response = await fetch(`${API_BASE}${path}`, { ...options, headers });
  } catch {
    throw new Error('Cannot connect to the Flask server. Make sure the backend is running.');
  }
  const data = await response.json().catch(() => ({}));
  if (!response.ok) {
    if (response.status === 401 && token) {
      localStorage.removeItem('smc_token');
      localStorage.removeItem('smc_session');
      window.location.href = '/login';
    }
    throw new Error(data.error || 'Something went wrong. Please try again.');
  }
  return data;
}
