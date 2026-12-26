// Node.js consumer — calls the Python ArenaBrain as if it were a local
// npm module. No REST client, no DTOs, no OpenAPI: Graftcode generates the
// strongly-typed Graft package from the hosted Python module.
//
// Setup (per https://docs.graftcode.com/quick-start/expose-backend/python
// and .../use-modules-from-any-technology/javascript):
//   1. Host the Python brain:      gg --modules ./services --port 8080
//      (install gg: curl -fsSL https://grft.dev/get/gg | sh)
//   2. gg prints an install command with a per-run registry GUID, e.g.:
//      npm install --registry https://grft.dev/<GUID>__free @graft/graft-arena-brain
//   3. node consumer/call-arena.mjs
//
// NOTE (honest status, 2026-12-26): this consumer is written to the official
// docs but has NOT been executed yet — the gg binary download was flagged by
// our sandbox execution-risk check and awaits the owner's approval to run.
// The engine itself is proven by tests/test_parity.py (Python ≡ JS).

import { GraftConfig, ArenaBrain } from "@graft/graft-arena-brain";

GraftConfig.host = process.env.GRAFT_HOST ?? "ws://localhost:8080/ws";

const catalog = await ArenaBrain.catalog();
console.log("grafts:", catalog.map((c) => `${c.id} (${c.language})`).join(", "));

const result = await ArenaBrain.battle(
  42,
  ["py-brain", "node-reflex", "go-shield"],
  ["cpp-blade", "java-forge", "ruby-charm"],
);
console.log(result.log.join("\n"));
console.log(`winner=${result.winner} rounds=${result.rounds}`);
