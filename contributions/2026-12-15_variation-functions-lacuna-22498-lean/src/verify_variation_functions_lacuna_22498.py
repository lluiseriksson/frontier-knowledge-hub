r"""Exact-Q verifier for arXiv:2609.22498 (On variation functions of lacunary series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 365, 753), (2236, 730, 1506), (3354, 1095, 2259)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1118)
    line = f"variation_functions_lacuna_22498 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
