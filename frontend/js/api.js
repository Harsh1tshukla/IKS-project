/**
 * Chandas API Client
 * Centralized API communication layer for all frontend pages
 */

const API_BASE = 'http://localhost:8000/api/v1';

// ─── Token Management ───────────────────────────────────────────────────────

const Auth = {
  getToken() { return localStorage.getItem('chandas_access_token'); },
  getRefresh() { return localStorage.getItem('chandas_refresh_token'); },
  setTokens(access, refresh) {
    localStorage.setItem('chandas_access_token', access);
    if (refresh) localStorage.setItem('chandas_refresh_token', refresh);
  },
  clear() {
    localStorage.removeItem('chandas_access_token');
    localStorage.removeItem('chandas_refresh_token');
    localStorage.removeItem('chandas_user');
  },
  isLoggedIn() { return !!this.getToken(); },
  getUser() {
    try { return JSON.parse(localStorage.getItem('chandas_user') || 'null'); }
    catch { return null; }
  },
  setUser(user) { localStorage.setItem('chandas_user', JSON.stringify(user)); },
};

// ─── Core Fetch Wrapper ─────────────────────────────────────────────────────

async function apiFetch(endpoint, options = {}) {
  const url = `${API_BASE}${endpoint}`;
  const token = Auth.getToken();

  const headers = {
    'Content-Type': 'application/json',
    ...(token ? { 'Authorization': `Bearer ${token}` } : {}),
    ...(options.headers || {}),
  };

  let response = await fetch(url, {
    ...options,
    headers,
    body: options.body ? JSON.stringify(options.body) : undefined,
  });

  // Auto-refresh token on 401
  if (response.status === 401 && Auth.getRefresh()) {
    const refreshed = await refreshAccessToken();
    if (refreshed) {
      headers['Authorization'] = `Bearer ${Auth.getToken()}`;
      response = await fetch(url, {
        ...options,
        headers,
        body: options.body ? JSON.stringify(options.body) : undefined,
      });
    } else {
      Auth.clear();
      if (!window.location.pathname.includes('login')) {
        window.location.href = '/pages/login.html?session=expired';
      }
      throw new Error('Session expired');
    }
  }

  if (!response.ok) {
    let errData;
    try { errData = await response.json(); } catch { errData = { detail: response.statusText }; }
    // Normalize error message into a readable string to avoid '[object Object]' in UI
    let msg = '';
    const detail = errData && errData.detail;
    if (Array.isArray(detail)) {
      // FastAPI validation errors: array of {loc, msg, type}
      msg = detail.map(d => (typeof d === 'string' ? d : d.msg || JSON.stringify(d))).join('; ');
    } else if (typeof detail === 'string') {
      msg = detail;
    } else if (errData && errData.message) {
      msg = errData.message;
    } else {
      try { msg = JSON.stringify(errData); } catch { msg = `HTTP ${response.status}`; }
    }

    throw new ApiError(msg, response.status, errData);
  }

  if (response.status === 204 || response.headers.get('content-length') === '0') return null;
  return response.json();
}

class ApiError extends Error {
  constructor(message, status, data) {
    super(message);
    this.status = status;
    this.data = data;
  }
}

async function refreshAccessToken() {
  const refresh = Auth.getRefresh();
  if (!refresh) return false;
  try {
    const res = await fetch(`${API_BASE}/auth/refresh`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ refresh_token: refresh }),
    });
    if (!res.ok) return false;
    const data = await res.json();
    Auth.setTokens(data.access_token, data.refresh_token);
    return true;
  } catch { return false; }
}

// ─── Auth API ───────────────────────────────────────────────────────────────

const AuthAPI = {
  async signup(data) {
    return apiFetch('/auth/signup', { method: 'POST', body: data });
  },
  async login(email, password, rememberMe = false) {
    const res = await apiFetch('/auth/login', {
      method: 'POST',
      body: { email, password, remember_me: rememberMe },
    });
    Auth.setTokens(res.access_token, res.refresh_token);
    const user = await this.me();
    Auth.setUser(user);
    return user;
  },
  async logout() {
    try { await apiFetch('/auth/logout', { method: 'POST' }); } catch {}
    Auth.clear();
    window.location.href = '/pages/login.html';
  },
  async me() { return apiFetch('/auth/me'); },
  async changePassword(currentPassword, newPassword) {
    return apiFetch('/auth/change-password', {
      method: 'POST',
      body: { current_password: currentPassword, new_password: newPassword },
    });
  },
  async forgotPassword(email) {
    return apiFetch('/auth/forgot-password', { method: 'POST', body: { email } });
  },
  async resetPassword(token, newPassword) {
    return apiFetch('/auth/reset-password', {
      method: 'POST',
      body: { token, new_password: newPassword },
    });
  },
  async verifyEmail(token) {
    return apiFetch('/auth/verify-email', { method: 'POST', body: { token } });
  },
};

// ─── Analysis API ───────────────────────────────────────────────────────────

const AnalysisAPI = {
  async analyze(text, script = null) {
    return apiFetch('/analysis/analyze', {
      method: 'POST',
      body: { text, script },
    });
  },
  async getHistory(params = {}) {
    const q = new URLSearchParams(params).toString();
    return apiFetch(`/analysis/history${q ? '?' + q : ''}`);
  },
  async getDetail(id) { return apiFetch(`/analysis/history/${id}`); },
  async update(id, data) {
    return apiFetch(`/analysis/history/${id}`, { method: 'PATCH', body: data });
  },
  async delete(id) {
    return apiFetch(`/analysis/history/${id}`, { method: 'DELETE' });
  },
  async getStats() { return apiFetch('/analysis/stats'); },
};

// ─── Chandas API ────────────────────────────────────────────────────────────

const ChandasAPI = {
  async list(params = {}) {
    const q = new URLSearchParams(params).toString();
    return apiFetch(`/chandas${q ? '?' + q : ''}`);
  },
  async get(id) { return apiFetch(`/chandas/${id}`); },
  async compare(a, b) { return apiFetch(`/chandas/compare?a=${a}&b=${b}`); },
  async toggleFavorite(id) {
    return apiFetch(`/chandas/${id}/favorite`, { method: 'POST' });
  },
  async getCategories() { return apiFetch('/chandas/categories'); },
};

// ─── Admin API ──────────────────────────────────────────────────────────────

const AdminAPI = {
  async dashboard() { return apiFetch('/admin/dashboard'); },
  async listUsers(params = {}) {
    const q = new URLSearchParams(params).toString();
    return apiFetch(`/admin/users${q ? '?' + q : ''}`);
  },
  async updateUser(id, data) {
    return apiFetch(`/admin/users/${id}`, { method: 'PATCH', body: data });
  },
  async deleteUser(id) {
    return apiFetch(`/admin/users/${id}`, { method: 'DELETE' });
  },
  async getLogs(params = {}) {
    const q = new URLSearchParams(params).toString();
    return apiFetch(`/admin/logs${q ? '?' + q : ''}`);
  },
  async createChandas(data) {
    return apiFetch('/admin/chandas', { method: 'POST', body: data });
  },
  async updateChandas(id, data) {
    return apiFetch(`/admin/chandas/${id}`, { method: 'PATCH', body: data });
  },
  async deleteChandas(id) {
    return apiFetch(`/admin/chandas/${id}`, { method: 'DELETE' });
  },
};

// ─── User API ───────────────────────────────────────────────────────────────

const UserAPI = {
  async getProfile() { return apiFetch('/users/me/profile'); },
  async updateProfile(data) {
    return apiFetch('/users/me/profile', { method: 'PATCH', body: data });
  },
};

// ─── Toast Notifications ────────────────────────────────────────────────────

const Toast = {
  container: null,
  init() {
    if (!this.container) {
      this.container = document.createElement('div');
      this.container.id = 'toast-container';
      document.body.appendChild(this.container);
    }
  },
  show(message, type = 'info', duration = 3500) {
    this.init();
    const icons = { success: '✓', error: '✕', warning: '⚠', info: 'ℹ' };
    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;
    toast.innerHTML = `<span>${icons[type] || 'ℹ'}</span><span>${message}</span>`;
    this.container.appendChild(toast);
    setTimeout(() => {
      toast.classList.add('fade-out');
      setTimeout(() => toast.remove(), 350);
    }, duration);
  },
  success(msg, dur) { this.show(msg, 'success', dur); },
  error(msg, dur)   { this.show(msg, 'error', dur || 5000); },
  warning(msg, dur) { this.show(msg, 'warning', dur); },
  info(msg, dur)    { this.show(msg, 'info', dur); },
};

// ─── Guard Helpers ──────────────────────────────────────────────────────────

function requireAuth() {
  if (!Auth.isLoggedIn()) {
    window.location.href = '/pages/login.html?redirect=' + encodeURIComponent(window.location.pathname);
    return false;
  }
  return true;
}

function requireAdmin() {
  if (!Auth.isLoggedIn()) {
    window.location.href = '/pages/login.html';
    return false;
  }
  const user = Auth.getUser();
  if (!user || !['admin', 'superadmin'].includes(user.role)) {
    window.location.href = '/pages/dashboard.html';
    return false;
  }
  return true;
}

// ─── UI Helpers ─────────────────────────────────────────────────────────────

function $(sel, ctx = document) { return ctx.querySelector(sel); }
function $$(sel, ctx = document) { return [...ctx.querySelectorAll(sel)]; }

function setLoading(btn, loading) {
  if (!btn) return;
  if (loading) {
    btn.dataset.originalText = btn.innerHTML;
    btn.innerHTML = '<span class="spinner"></span>';
    btn.disabled = true;
  } else {
    btn.innerHTML = btn.dataset.originalText || btn.innerHTML;
    btn.disabled = false;
  }
}

function formatDate(iso) {
  if (!iso) return '—';
  return new Intl.DateTimeFormat('en-IN', {
    year: 'numeric', month: 'short', day: 'numeric',
    hour: '2-digit', minute: '2-digit',
  }).format(new Date(iso));
}

function formatNumber(n) {
  if (n == null) return '—';
  return new Intl.NumberFormat('en-IN').format(n);
}

function debounce(fn, ms = 300) {
  let t;
  return (...args) => { clearTimeout(t); t = setTimeout(() => fn(...args), ms); };
}

function renderPatternHTML(pattern) {
  return pattern.split('').map(ch => {
    if (ch === '|') return `<span class="pattern-char sep">|</span>`;
    return `<span class="pattern-char ${ch}">${ch}</span>`;
  }).join('');
}

function renderSyllables(syllables) {
  return syllables.map(s => {
    const cls = s.weight === 'G' ? 'guru' : 'laghu';
    const isMismatch = s.is_mismatch ? ' mismatch' : '';
    return `
      <div class="syllable-block ${cls}${isMismatch}" title="${s.reason}">
        <div class="syllable-text">${s.text || '?'}</div>
        <div class="syllable-weight">${s.weight}</div>
      </div>`;
  }).join('');
}

// ─── Initialize Navbar User Display ─────────────────────────────────────────

function initNavbarUser() {
  const user = Auth.getUser();
  const loginBtn = document.getElementById('nav-login-btn');
  const userMenu = document.getElementById('nav-user-menu');
  const userNameEl = document.getElementById('nav-user-name');
  const logoutBtn = document.getElementById('nav-logout-btn');
  const adminLink = document.getElementById('nav-admin-link');

  if (user && Auth.isLoggedIn()) {
    if (loginBtn) loginBtn.classList.add('hidden');
    if (userMenu) userMenu.classList.remove('hidden');
    if (userNameEl) userNameEl.textContent = user.username || user.email;
    if (adminLink && ['admin', 'superadmin'].includes(user.role)) {
      adminLink.classList.remove('hidden');
    }
  } else {
    if (loginBtn) loginBtn.classList.remove('hidden');
    if (userMenu) userMenu.classList.add('hidden');
  }

  if (logoutBtn) {
    logoutBtn.addEventListener('click', () => AuthAPI.logout());
  }
}

// ─── Keyboard Shortcuts ──────────────────────────────────────────────────────

document.addEventListener('keydown', (e) => {
  // Ctrl/Cmd + K = go to analyze
  if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
    e.preventDefault();
    window.location.href = '/pages/analyze.html';
  }
  // Escape closes modals
  if (e.key === 'Escape') {
    $$('.modal-overlay:not(.hidden)').forEach(m => m.classList.add('hidden'));
    $$('.dropdown-menu:not(.hidden)').forEach(d => d.classList.add('hidden'));
  }
});

// Auto-close dropdowns on outside click
document.addEventListener('click', (e) => {
  $$('.dropdown-menu:not(.hidden)').forEach(menu => {
    if (!menu.closest('.dropdown').contains(e.target)) {
      menu.classList.add('hidden');
    }
  });
});

// Initialize on DOM ready
document.addEventListener('DOMContentLoaded', initNavbarUser);
