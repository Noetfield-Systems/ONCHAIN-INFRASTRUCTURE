# Technical whitepaper — Onchain Infrastructure v0.1

## Abstract
Payment and ledger systems lose exact transaction correlation, asset identity, finality and duplicate handling across chains. This program combines source-backed discovery, bounded specialist tools, independently reproducible engineering and a commercial delivery loop. Current code is an initial deterministic reference instrument, not an industrial platform.

## Architecture
Input provenance → strict schema and exact arithmetic where applicable → bounded specialist operation → explicit result and limitations → independently reproduced acceptance → source-owned delivery and outcome. Research automation proposes hypotheses and experiments; maintained upstream components perform domain-specific work; no parallel execution control plane is introduced.

## Technical workstreams
1. Qualify a concrete payment or reconciliation integration with a decision maker and budget.
2. Extend receipt matching to finality/reorg-aware provider adapters with contract and recipient validation.
3. Run isolated provider sandbox tests; verify exact invoice, receipt, settlement and independent payee reconciliation.

## Threat and failure model
Untrusted caller data, ambiguous source identity, stale specifications, duplicate events, incomplete inventory, unverified authorization or finality, and false inference from synthetic data. Never process production secrets or financial authority in this prototype. Do not infer actual security, successful migration, settlement, or adoption from a local test.

## Evaluation
Pin revision and toolchain; preserve exact fixtures, reference output and negative cases. Compare equivalent workloads with upstream baseline, document gaps and cost, publish reproducible evidence. Independent review is separate from successful CI.

## Economic thesis
Fixed-scope wallet/payment integration and reconciliation engineering; paid milestones around actual buyer backlog. Repeated buyer requests and paid acceptance inform productization. Open-source contribution creates verifiable expertise; grant applications are not booked revenue. Avoid speculative recurring cost.
