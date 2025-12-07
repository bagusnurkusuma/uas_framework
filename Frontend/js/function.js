// js/config.js
const API_URL = 'http://127.0.0.1:8000/api';

const API_ENDPOINTS = {
    login: `${API_URL}/auth/login/`,
    register: `${API_URL}/auth/register/`,
    logout: `${API_URL}/auth/logout/`,
    profile: `${API_URL}/auth/profile/`,
    books: `${API_URL}/books/`,
    members: `${API_URL}/members/`,
    borrowings: `${API_URL}/borrowings/`,
    statistics: `${API_URL}/borrowings/statistics/`,
};

// Fungsi untuk get token
function getToken() {
    return localStorage.getItem('token');
}

// Fungsi untuk set token
function setToken(token) {
    localStorage.setItem('token', token);
}

// Fungsi untuk remove token
function removeToken() {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
}

// Fungsi untuk get user
function getUser() {
    const user = localStorage.getItem('user');
    return user ? JSON.parse(user) : null;
}

// Fungsi untuk set user
function setUser(user) {
    localStorage.setItem('user', JSON.stringify(user));
}

// Fungsi untuk cek login
function isLoggedIn() {
    return getToken() !== null;
}

// Fungsi untuk redirect ke login jika belum login
function requireLogin() {
    if (!isLoggedIn()) {
        window.location.href = 'login.html';
    }
}

// Fungsi untuk fetch dengan authorization
function fetchWithAuth(url, options = {}) {
    const token = getToken();
    
    if (token) {
        options.headers = {
            ...options.headers,
            'Authorization': `Token ${token}`,
            'Content-Type': 'application/json',
        };
    }
    
    return fetch(url, options);
}