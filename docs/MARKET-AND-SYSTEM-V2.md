# Settlement Exception Workbench — market and system specification v2

## Ideal customer profile
Fintech platform lead with reconciliation exceptions; payment provider integrator; issuer platform with ledger mismatch. Prefer buyer-controlled sandbox and known transaction volume; no custody.

## Commercial offer and unit economics
Paid payment reconciliation integration sprint, proposed US$4,900; follow-on monitoring by contracted scope. No transaction-volume fee assumed. Verify payer, budget, exact acceptance and cost before agreeing a contract. No assumed demand or collected revenue. Model contribution as collected service fee minus direct delivery, partner fees, compute and founder labor. Sell existing capability independently of productization.

## Benchmark and reuse matrix (2026-12-05)
- [Circle](https://developers.circle.com/): Provider-native payment and stablecoin interfaces. Public documented reference, not measured parity.
- [Bridge](https://docs.bridge.xyz/): Transfer integration benchmark. Public documented reference, not measured parity.
- [Fireblocks](https://developers.fireblocks.com/): Custody/provider integration, not replace provider. Public documented reference, not measured parity.
- [Coinbase](https://docs.cdp.coinbase.com/): Developer APIs. Public documented reference, not measured parity.
- [ERC-20](https://eips.ethereum.org/EIPS/eip-20): Asset transfer semantics. Public documented reference, not measured parity.

## System design
Canonical invoice → provider event identity → block lineage/finality observations → amount and asset reconciliation → exception queue → independently verified settlement. No private keys or automatic funds movement.

## Acceptance metrics
Unmatched, partial, overpaid, ambiguous, orphaned events; duplicate delivery handling; reconciliation latency; independently confirmed settlement.

## Current deliverable
Run `python workbench.py fixtures/workbench.json` and `python -m unittest discover -s tests -v`. The workbench accepts explicit evidence; synthetic tests do not establish upstream or production performance.

## Next production qualification
Add provider sandbox adapters and reorg observations; qualify payment event replay, invoice idempotency and payer-specific acceptance. Pin upstream revisions, verify licenses, run positive/negative tests, retain reproducible receipts. Use existing signal and execution infrastructure; no new paid service. Source-linked buyer response, accepted scope, actual delivery and cleared cash are distinct. Do not hold legitimate sales for benchmark completion.
