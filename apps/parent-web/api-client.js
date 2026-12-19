export class ApiError extends Error {
  constructor(status, message) {
    super(message);
    this.name = "ApiError";
    this.status = status;
  }
}

export class ApiClient {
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
    } catch (error) {
      throw new ApiError(0, "ارتباط با سرور برقرار نشد. اتصال شبکه و آدرس API را بررسی کنید.");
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
      const message =
        typeof payload?.detail === "string"
          ? payload.detail
          : `درخواست با خطای HTTP ${response.status} روبه‌رو شد.`;
      throw new ApiError(response.status, message);
    }

    return payload;
  }

  requestOtp(phoneNumber) {
    return this.request("/auth/otp/request", {
      method: "POST",
      body: { phone_number: phoneNumber },
      auth: false,
    });
  }

  verifyOtp(phoneNumber, challengeId, code) {
    return this.request("/auth/otp/verify", {
      method: "POST",
      body: {
        phone_number: phoneNumber,
        challenge_id: challengeId,
        code,
      },
      auth: false,
    });
  }

  logout() {
    return this.request("/auth/logout", { method: "POST" });
  }

  listChildren() {
    return this.request("/children");
  }

  createChild(payload) {
    return this.request("/children", { method: "POST", body: payload });
  }

  deactivateChild(childId) {
    return this.request(`/children/${encodeURIComponent(childId)}`, { method: "DELETE" });
  }

  recordConsent(childId, payload) {
    return this.request(
      `/children/${encodeURIComponent(childId)}/consents`,
      { method: "POST", body: payload },
    );
  }

  listObjectives() {
    return this.request("/curriculum/objectives");
  }

  getLearningProgress(childId) {
    return this.request(
      `/children/${encodeURIComponent(childId)}/learning/progress`,
    );
  }

  getDueReviews(childId) {
    return this.request(
      `/children/${encodeURIComponent(childId)}/learning/review`,
    );
  }
}
