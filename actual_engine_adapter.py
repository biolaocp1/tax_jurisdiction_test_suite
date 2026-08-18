
"""
Adapter for the real tax engine.

Required:
    calculate(Scenario) -> TaxResult

TaxResult should expose:
    total_tax
    components[]:
        jurisdiction_id
        taxable_base
        applied_rate
        tax

A total-only API is insufficient for strong diagnostics because duplicate districts,
phantom jurisdictions, cap misallocation, and component rounding errors can hide behind a
plausible grand total.

Build the jurisdiction universe independently from the engine under test:
- rate-vendor files
- maintained tax-rule corpus
- official jurisdiction/rule sources where your compliance process requires them

Do not copy the engine's own configuration into the test oracle.

Add documented exceptions to metadata rather than globally weakening invariants.
"""
class ActualTaxEngineAdapter:
    def calculate(self,scenario):
        raise NotImplementedError
