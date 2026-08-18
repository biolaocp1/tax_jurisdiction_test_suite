# Multi-Jurisdiction Sales-Tax Test Suite

Property/metamorphic testing framework for a tax engine with thousands of overlapping US
jurisdictions.

## Four evidence tiers

1. **Hard invariants** — mathematically or structurally impossible results.
   - total must equal sum of components
   - no phantom jurisdiction
   - no duplicate jurisdiction component
   - no negative tax on a positive sale
   - no negative taxable base
   - component rates stay within sane bounds

2. **Documented rule conformance** — production adapter should derive these tests from an
   independently maintained rule corpus, never the engine's own configuration.

3. **Metamorphic checks** — compare related inputs when an absolute answer is unavailable.
   - jurisdiction ordering should not change customer total
   - zero-value transaction has zero tax
   - refund symmetry
   - increasing price cannot lower tax except for an explicitly documented exception

4. **Suspicion heuristics** — these do **not** assert a legal error. They create a ranked
   manual-verification queue.
   - effective rate above documented stack
   - discontinuity at an excess threshold
   - local cap allocation inconsistent with adoption order
   - duplicate components
   - production extensions: unexplained rate cliffs, peer-jurisdiction outliers,
     unusual rounding asymmetry and sourcing anomalies

## Scenario generation

The controlled campaign exercises:
- state + county + city + special-district stacks
- deep stacks with multiple special districts
- general, grocery and clothing categories
- boundary prices around $110 and $175
- rounding-tie amounts
- quantity variation
- discounts
- shipping
- holiday/non-holiday dates

In production, replace the synthetic universe with an independent jurisdiction/rule corpus.
The rule-bearing dimensions should receive exhaustive crossing; pairwise sampling should only
reduce the less critical dimensions.

## Why component detail is required

A plausible final total does not prove correctness. A local-cap implementation can send the right
total amount to the wrong jurisdiction. The adapter therefore requires per-jurisdiction:
- taxable base
- applied rate
- tax amount

If the existing engine only exposes a grand total, adding an audit/explanation surface is an
important prerequisite for high-confidence testing.

## Controlled fixture

The included engine deliberately contains:
- banker's-rounding defect on one jurisdiction family
- excess-threshold implemented as a cliff
- local-cap allocation in the wrong order
- duplicate special-district component

These are synthetic defects used to validate the test suite, not claims about real jurisdictions.

## Manual verification

The queue is ranked by an exposure proxy rather than by signal name. For production, replace the
proxy with historical transaction volume/revenue per jurisdiction combination so the human review
budget goes to the highest financial/compliance exposure first.
