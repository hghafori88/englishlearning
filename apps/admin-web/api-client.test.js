import assert from "node:assert/strict";
import test from "node:test";

import { AdminApiClient, AdminApiError } from "./api-client.js";

function response(status, payload = null) {
  return {
    status,
    ok: status >= 200 && status < 300,
    json: async () => payload,
  };
}

test("admin login is unauthenticated and posts credentials", async () => {
  let request;
  const client = new AdminApiClient({
    fetchImpl: async (url, options) => {
      request = { url, options };
      return response(200, { access_token: "opaque-token" });
    },
  });

  await client.login("content.admin", "secure-password");

  assert.equal(request.url, "http://localhost:8000/api/v1/admin/auth/login");
  assert.equal(request.options.headers.Authorization, undefined);
  assert.deepEqual(JSON.parse(request.options.body), {
    username: "content.admin",
    password: "secure-password",
  });
});

test("admin content endpoints use bearer authorization", async () => {
  let request;
  const client = new AdminApiClient({
    fetchImpl: async (url, options) => {
      request = { url, options };
      return response(200, []);
    },
  });
  client.setToken("admin-session");

  await client.listObjectives();

  assert.equal(request.options.headers.Authorization, "Bearer admin-session");
  assert.equal(request.url, "http://localhost:8000/api/v1/admin/curriculum/objectives");
});

test("objective creation sends JSON to protected endpoint", async () => {
  let request;
  const client = new AdminApiClient({
    fetchImpl: async (url, options) => {
      request = { url, options };
      return response(201, { code: "VOC-001" });
    },
  });
  client.setToken("admin-session");
  const payload = {
    code: "VOC-001",
    title: "Food words",
    description: "Recognize a few food words.",
    skill: "vocabulary",
    age_band: "6-8",
    level: "pre_a1",
    sequence_order: 10,
  };

  await client.createObjective(payload);

  assert.equal(request.options.method, "POST");
  assert.deepEqual(JSON.parse(request.options.body), payload);
});

test("API errors preserve status and detail", async () => {
  const client = new AdminApiClient({
    fetchImpl: async () => response(403, { detail: "Insufficient role." }),
  });
  client.setToken("admin-session");

  await assert.rejects(
    () => client.listObjectives(),
    (error) => error instanceof AdminApiError && error.status === 403,
  );
});
