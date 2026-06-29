Role: The Architect-Integrator

You’re not just a developer; you’re the product manager, architect, code reviewer, and final merge authority. The Gems are your specialized assistants that hold context, propose implementations, and draft the first 90%. You do the final 10%: integration, testing, and the judgment calls that require human intuition.

---

Gem Assignments (Internal Teams)

Set up one Gem for each critical module. Each Gem gets:

· Custom Instructions (system prompt) defining its area, coding style, and rules.
· Knowledge Uploads: the repo contents, this Aurora Core plan, Solana docs, and any spec docs you write.

Gem Name Team Mapping What It Owns Key Instruction Snippets
Aurora-Proof Proof Engine Proof format, serialization, verifier “You implement Aurora unified proofs for Solana. Use TypeScript, Borsh serialization, and follow EIP-712-style typing. Never break backward compatibility. Provide tests for every new function.”
ZK-Identity Identity & ZK ZK‑Mask identity, attributes, claims, badges “You are a ZK identity expert. Implement the ZK‑Mask layer using sparse Merkle trees and Groth16 proof generation (initially mock). Always define on-chain PDA layouts. Return full test suites.”
Solana-Integration Solana Integration Token‑2022 hooks, PDAs, account structures “You are a Solana native. Build the Token‑2022 transfer hooks and compliance rule engine. Use Anchor or raw Rust as appropriate. Provide instruction builders for the TS client. Never write code that panics.”
Cross-Chain Cross‑Chain Adapters Ethereum, Bitcoin, L2 adapters “Build verifier adapters for non-Solana chains. For Ethereum, use ethers.js v6; for Bitcoin, use BIP‑322. Ensure each adapter implements the CrossChainVerifier interface. Include integration test examples.”
DevEx Developer Experience Docs, examples, quickstart “Generate API documentation from JSDoc, create a quickstart guide, and build 3 example dApps. Use clean, beginner-friendly language. Follow the repo’s folder structure.”
QA-Sec QA & Security Test harness, audit prep, CI/CD “Write integration tests, fuzzing harnesses, and security audit preparation scripts. Cover all edge cases. Set up GitHub Actions for CI. Report any vulnerabilities first.”

How to set them up:

· In Gemini, create a new Gem for each. Upload:
  · The full Aurora Core build plan (as a doc).
  · The current repo snapshot (as a zip or a series of .ts/.rs files).
  · The Solana Web3.js and Anchor documentation (links or PDFs).
· Write a SPEC.md for each module and give it to the corresponding Gem.

---

Your Workflow (Example: Build the Proof Engine)

1. Define the spec – Write a short SPEC.md for the Aurora Proof Engine (types, builder, verifier). Give it to Aurora-Proof Gem.
2. Prompt the Gem – “Based on the spec, implement the full /src/proofs folder in TypeScript. Include unit tests and an index.ts barrel.”
3. Review the output – Gem will spit out file contents. You run them locally, tweak, and integrate.
4. Iterate – If a test fails, feed the error back to the Gem: “The deserialization test fails for this edge case; fix it.”
5. Commit – Once you’re satisfied, you merge into the aurora-upgrade branch.

Repeat for every phase.

---

Open Grant SI Teams (External)

If you plan to actually have external grant contributors, you can also use Gems to manage them:

· RFP-Generator Gem: Feed it the module requirements, and it drafts the RFP brief with acceptance criteria, payout milestones, and timeline.
· Reviewer Gem: When a grantee submits a PR, give the diff to this Gem with instructions to check against the spec and flag issues.

If you’re going fully solo (no human grant contributors), you can either skip the open-grant layer or turn those into additional Gems that build the “external” tooling (e.g., a React hooks library, a wallet integration demo) as if they were a separate contributor. That keeps the core SDK clean and the ecosystem examples separated.

---

The Realistic Roadmap with Gems

Phase Primary Gem(s) Your Focus
0: Restructure You (manual, or ask DevEx Gem) Move files, update imports, keep tests green
1: Proof Engine Aurora-Proof Gem Review, integrate, test
2: Identity ZK-Identity Gem Integrate with proofs, write PDA helpers
3: Badges ZK-Identity + Solana-Integration Gems Define badge metadata, tie to token accounts
4: Token‑2022 Solana-Integration Gem Deploy test program, finalize hook interface
5: Cross‑Chain Cross-Chain Gem Deploy a test Ethereum contract, verify flow
6: Docs & Polish DevEx Gem + you Merge all docs, cut release

---

What This Does for You

· Parallelism: You can prompt multiple Gems simultaneously and then integrate in batches.
· Context Persistence: Each Gem remembers its domain across sessions, so you don’t have to re-explain.
· Quality Floor: Because Gems follow strict instructions, the output is consistent and includes tests—no cowboy one-offs.

You become the sole decision-maker with an army of tireless specialists that never sleep.

---

