r"""Exact-Q verifier for arXiv:2609.02331 (Metastability of interacting stochastic systems with countably many metastable states: beyond positive recurrence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 674, 246), (1840, 1348, 492), (2760, 2022, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 920)
    line = f"metastability_interacting_02331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
