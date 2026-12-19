import assert from "node:assert/strict";
import test from "node:test";

import { ApiClient, ApiError } from "./api-client.js";

function response(status, payload = null) {
  return {
    status,
    ok: status >= 200 && status < 300,
    json: async () => payload,
  };
}

test("OTP request is unauthenticated and sends E.164 phone number", async () => {
  let captured;
  const client = new ApiClient({
    baseUrl: "https://api.example.test/api/v1/",
    fetchImpl: async (url, options) => {
      captured = { url, options };
      return response(202, { challenge_id: "challenge", expires_at: "2030-01-01T00:00:00Z" });
    },
  });

  await client.requestOtp("+491701234567");

  assert.equal(captured.url, "https://api.example.test/api/v1/auth/otp/request");
  assert.equal(captured.options.method, "POST");
  assert.equal(captured.options.headers.Authorization, undefined);
  assert.deepEqual(JSON.parse(captured.options.body), { phone_number: "+491701234567" });
});

test("authenticated requests attach the bearer token", async () => {
  let captured;
  const client = new ApiClient({
    fetchImpl: async (url, options) => {
      captured = { url, options };
      return response(200, []);
    },
  });
  client.setToken("session-secret");

  await client.listChildren();

  assert.equal(captured.options.headers.Authorization, "Bearer session-secret");
  assert.equal(captured.url, "http://localhost:8000/api/v1/children");
});

test("API errors preserve HTTP status and server detail", async () => {
  const client = new ApiClient({
    fetchImpl: async () => response(503, { detail: "SMS unavailable" }),
  });

  await assert.rejects(
    () => client.requestOtp("+491701234567"),
    (error) => error instanceof ApiError && error.status === 503 && error.message === "SMS unavailable",
  );
});

test("204 responses return null without parsing a body", async () => {
  const client = new ApiClient({
    fetchImpl: async () => response(204),
  });
  client.setToken("session-secret");

  assert.equal(await client.deactivateChild("child-id"), null);
});

test("network failures return an explicit connection error", async () => {
  const client = new ApiClient({
    fetchImpl: async () => {
      throw new TypeError("network failure");
    },
  });

  await assert.rejects(
    () => client.listChildren(),
    (error) => error instanceof ApiError && error.status === 0,
  );
});
