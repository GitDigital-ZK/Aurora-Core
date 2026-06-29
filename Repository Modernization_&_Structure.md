Phase 0: Repository Modernization & Structure

Goal: reorganize the fork to the Aurora folder layout without breaking existing functionality.

```
/src
  /identity        # ZK‑mask identity layer
  /kyc             # KYC logic (existing, refactored)
  /aml             # AML screening (existing, refactored)
  /proofs          # Aurora proof engine
  /solana          # Solana‑specific adapters (transactions, accounts, PDAs)
  /token2022       # Token‑2022 transfer hooks & compliance
  /adapters        # Cross‑chain adapters (Ethereum, Bitcoin, L2s)
/tests
  /identity
  /proofs
  /token2022
  /adapters
/examples
  /quickstart
  /token-gating
  /cross-chain
/docs
  /api
  /architecture
  /guides
/scripts          # build, test, deploy helpers
```

Actions:

1. Create the new folder tree.
2. Move existing code into /kyc and /aml, keeping public APIs stable.
3. Update all imports to the new paths (@aurora-core/solana/kyc etc.).
4. Make sure the test suite still passes.
5. Add an index.ts barrel export that re‑exports the stable v1 API.

---

Phase 1: Aurora Proof Engine Integration

Why: The SDK must speak the same proof format as other Aurora chains.

Module: /src/proofs

Key deliverables:

· ProofFormat type (unified JSON structure)
· ProofBuilder for Solana (ECDSA/Ed25519 based)
· ProofVerifier on‑chain and off‑chain
· Serialization/deserialization to/from Solana account data
· Support for multi‑chain adapters (Ethereum EIP‑712 typed data, Bitcoin message signing, etc.)

Naming conventions:

· createAuroraProof(...)
· verifyAuroraProof(...)
· serializeProofForOnChain(...)
· deserializeProofFromAccountInfo(...)

Files (initial set):

```
src/proofs/
  types.ts          // AuroraProof, ProofPayload, ChainId, etc.
  builder.ts        // proof construction
  verifier.ts       // verification logic
  serialization.ts  // borsh / buffer helpers
  index.ts
```

Migration: existing raw signatures become Aurora proofs where applicable; old verifySignature calls are wrapped with the new verifier.

---

Phase 2: ZK‑Mask Identity Layer

Why: Replace the old “raw KYC identity” with a privacy‑preserving ZK identity system.

Module: /src/identity

Core concepts:

· ZKIdentity: a commitment to an identity
· ZKAttribute: a private attribute (e.g., age >= 18)
· ZKClaim: a disclosure of one or more attributes with a ZK proof
· ZKRevocation: ability to revoke a claim

Implementation details:

· Use a sparse Merkle tree for attribute storage (on‑chain root)
· Groth16 or Nova proofs (initially off‑chain with on‑chain verifier)
· PDA derivation: [“zk-identity”, user_pubkey]
· Identity creation: createZKIdentity(owner, attributes) → identityPDA
· Attribute issuance: addAttribute(identity, attribute, proof) (by an authorized issuer)
· Claim presentation: presentClaim(identity, attributesToDisclose, context) → proof

Files:

```
src/identity/
  types.ts         // ZKIdentity, Attribute, Claim, Revocation
  crypto.ts        // hash, commitment scheme
  prover.ts        // ZK proof generation (initially mock or WASM)
  verifier.ts      // on‑chain verifier call
  pda.ts           // PDA helpers
  revocation.ts
  index.ts
```

Integration with old KYC: The existing KYC level (e.g., “basic”, “advanced”) becomes a set of ZK attributes, and the old is_kyc_verified function now checks a valid ZK claim for required attributes.

---

Phase 3: ZK‑Badge Authority Hooks

Why: Solana can issue compliance badges as non‑transferable SPL tokens with embedded ZK proofs.

Module: will live partially in /src/token2022 and /src/identity

Badge types:

· ComplianceBadge
· ResidencyBadge
· AgeBadge
· RiskBadge

Implementation:

· Use Token‑2022 with the NonTransferable extension (or a custom transfer hook that checks ZK proof of badge authority).
· Mint authority is the badge issuer; badge metadata includes the attribute commitment.
· issueBadge(recipient, badgeType, proof) → mints a badge token to recipient after verifying the proof.
· On‑chain hooks: transfer_hook rejects any transfer (if non‑transferable). For upgradable badges, a validate_badge instruction checks the current ZK proof.

Files:

```
src/token2022/
  badges.ts        // badge issuance and verification
  hooks.ts         // transfer hook implementation
src/identity/
  badge_authority.ts // interfaces for badge issuers
```

---

Phase 4: Token‑2022 Compliance Enforcement

Why: This is where Solana tokens enforce KYC/AML on‑chain.

Module: /src/token2022

Key features:

· Transfer hook that calls a compliance program
· Rule engine: configurable rules (e.g., “sender must have residency badge X”, “recipient age >= 18”)
· Proof verification inside the hook (using the Aurora proof verifier)
· Whitelist/blacklist management

Implementation:

· Define a ComplianceRule enum (e.g., SenderResidency, RecipientAge, RiskLevel)
· Provide a createComplianceTransferHook(programId, rules) function that generates the proper hook instruction.
· On‑chain program: a separate small program (or built into the Aurora verifier) that evaluates rules and returns an error if proof fails. (Can start as a reference implementation.)

Files:

```
src/token2022/
  compliance.ts      // rule definition, instruction builder
  hooks.ts           // transfer hook integration
  verifier_program/  # optional: anchor program for on-chain rule checking
```

Migration: If the old SDK had a basic transfer hook, extend it with rule configuration and Aurora proof verification.

---

Phase 5: Aurora Cross‑Chain Adapter

Why: Allow Ethereum/Bitcoin/L2s to verify Solana‑generated proofs.

Module: /src/adapters

Design:

· Each adapter implements CrossChainVerifier interface: verifyProof(proof, targetChain) → bool
· For Ethereum: generate an EIP‑712 typed data signature from the proof, verify via Solidity verifier contract.
· For Bitcoin: use a Bitcoin‑compatible signature wrapper (e.g., BIP‑322 simple signing) that can be verified in Bitcoin script.
· For L2s: use their native message verification bridges.

First version: Ethereum adapter using the @metaplex-foundation/js or generic ethers v6 to call a pre‑deployed verifier contract.

Files:

```
src/adapters/
  types.ts          // CrossChainVerifier, ChainId
  ethereum.ts       // Ethereum/EVM adapter
  bitcoin.ts        // Bitcoin adapter (BIP‑322)
  stacks.ts         // L2 examples
  index.ts
```

---

Phase 6: Documentation & Developer Ergonomics

Goal: Turn the repo into a real SDK.

Deliverables:

· /docs/api – autogenerated from JSDoc (Typedoc)
· Architecture diagram in /docs/architecture.md
· Quickstart guide in /docs/quickstart.md using a real example (token gating)
· Integration guides for identity, badges, cross‑chain
· Example apps:
  · examples/quickstart/ – basic KYC verification
  · examples/token-gating/ – a token that requires a residency badge
  · examples/cross-chain/ – issue proof on Solana, verify on Ethereum

Actions:

· Add JSDoc comments to all public APIs.
· Set up GitHub Actions to build docs and deploy to GitHub Pages.
· Include thorough README with badges, install instructions, and architecture overview.

---

Migration Plan (Old → Aurora)

1. Freeze the old API – mark the v1 exports as deprecated but keep them until Phase 2.
2. Replace internal calls – e.g., isKycVerified becomes a thin wrapper that calls presentClaim under the hood.
3. Test coverage – ensure old integration tests pass with the new implementations by using compatibility adapters.
4. Release alpha when Phase 1–2 are done, beta at Phase 4, stable at Phase 6.
5. Full deprecation of old API after 2 stable releases.

