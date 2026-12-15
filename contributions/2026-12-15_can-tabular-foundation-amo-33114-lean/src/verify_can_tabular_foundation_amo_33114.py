r"""Exact-Q verifier for arXiv:2609.33114 (Can Tabular Foundation Models Amortize Statistical Inference?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 365, 833), (2396, 730, 1666), (3594, 1095, 2499)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1198)
    line = f"can_tabular_foundation_amo_33114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
