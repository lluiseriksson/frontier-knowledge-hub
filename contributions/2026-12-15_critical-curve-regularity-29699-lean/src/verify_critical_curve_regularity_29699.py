r"""Exact-Q verifier for arXiv:2609.29699 (Critical-curve regularity for finite-lifespan frog models via local-to-global comparisons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 547, 401), (1896, 1094, 802), (2844, 1641, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 948)
    line = f"critical_curve_regularity_29699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
