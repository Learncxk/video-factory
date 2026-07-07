const API_BASE = '';  // '' = use Vite proxy in dev

async function request(path, options = {}) {
  const url = `${API_BASE}${path}`;
  const config = {
    headers: { 'Content-Type': 'application/json', ...options.headers },
    ...options,
  };
  const res = await fetch(url, config);
  if (!res.ok) {
    const error = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(error.detail || `HTTP ${res.status}`);
  }
  const text = await res.text();
  return text ? JSON.parse(text) : null;
}

export const api = {
  // Projects
  listProjects: () => request('/api/projects'),
  getProject: (id) => request(`/api/projects/${id}`),
  createProject: (data) =>
    request('/api/projects', { method: 'POST', body: JSON.stringify(data) }),
  updateProject: (id, data) =>
    request(`/api/projects/${id}`, { method: 'PATCH', body: JSON.stringify(data) }),

  // Topics
  generateTopics: (projectId, count = 6) =>
    request(`/api/projects/${projectId}/topics/generate`, {
      method: 'POST',
      body: JSON.stringify({ count }),
    }),
  selectTopic: (projectId, topicId) =>
    request(`/api/projects/${projectId}/topics/select`, {
      method: 'POST',
      body: JSON.stringify({ topic_id: topicId }),
    }),

  // Script
  generateScript: (projectId, topicId) =>
    request(`/api/projects/${projectId}/script/generate`, {
      method: 'POST',
      body: JSON.stringify({ topic_id: topicId }),
    }),
  reviseScript: (projectId, style) =>
    request(`/api/projects/${projectId}/script/revise`, {
      method: 'POST',
      body: JSON.stringify({ style }),
    }),

  // Storyboard
  generateStoryboard: (projectId, style = '现实主义电影感') =>
    request(`/api/projects/${projectId}/storyboard/generate`, {
      method: 'POST',
      body: JSON.stringify({ style }),
    }),

  // Export
  getExportUrl: (projectId) => `/api/projects/${projectId}/export`,
};
