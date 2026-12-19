export class AdminApiError extends Error {
  constructor(status, message) {
    super(message);
    this.name = "AdminApiError";
    this.status = status;
  }
}

export class AdminApiClient {
  constructor({
    baseUrl = "http://localhost:8000/api/v1",
    fetchImpl = globalThis.fetch,
  } = {}) {
    this.baseUrl = baseUrl.replace(/\/$/, "");
    this.fetchImpl = fetchImpl;
    this.token = null;
  }

  setToken(token) {
    this.token = token;
  }

  clearToken() {
    this.token = null;
  }

  async request(path, { method = "GET", body, auth = true } = {}) {
    const headers = { Accept: "application/json" };
    const options = { method, headers };
    if (body !== undefined) {
      headers["Content-Type"] = "application/json";
      options.body = JSON.stringify(body);
    }
    if (auth && this.token) {
      headers.Authorization = `Bearer ${this.token}`;
    }

    let response;
    try {
      response = await this.fetchImpl(`${this.baseUrl}${path}`, options);
    } catch {
      throw new AdminApiError(0, "ارتباط با API برقرار نشد.");
    }

    let payload = null;
    if (response.status !== 204) {
      try {
        payload = await response.json();
      } catch {
        payload = null;
      }
    }
    if (!response.ok) {
      const message = typeof payload?.detail === "string"
        ? payload.detail
        : `خطای HTTP ${response.status}`;
      throw new AdminApiError(response.status, message);
    }
    return payload;
  }

  login(username, password) {
    return this.request("/admin/auth/login", {
      method: "POST",
      body: { username, password },
      auth: false,
    });
  }

  logout() {
    return this.request("/admin/auth/logout", { method: "POST" });
  }

  listObjectives() {
    return this.request("/admin/curriculum/objectives");
  }

  createObjective(payload) {
    return this.request("/admin/curriculum/objectives", {
      method: "POST",
      body: payload,
    });
  }

  updateObjective(id, payload) {
    return this.request(
      `/admin/curriculum/objectives/${encodeURIComponent(id)}`,
      { method: "PATCH", body: payload },
    );
  }

  archiveObjective(id) {
    return this.request(
      `/admin/curriculum/objectives/${encodeURIComponent(id)}`,
      { method: "DELETE" },
    );
  }
}
