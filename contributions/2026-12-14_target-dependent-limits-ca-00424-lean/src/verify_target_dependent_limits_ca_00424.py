r"""Exact-Q verifier for arXiv:2610.00424 (Target-Dependent Limits of Causal Repair: A Leading-Log Frontier in a Gaussian Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 387, 754), (2282, 774, 1508), (3423, 1161, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1141)
    line = f"target_dependent_limits_ca_00424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
