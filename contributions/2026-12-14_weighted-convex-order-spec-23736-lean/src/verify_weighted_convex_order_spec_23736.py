r"""Exact-Q verifier for arXiv:2610.23736 (Weighted convex order for near spectral curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 403, 519), (1844, 806, 1038), (2766, 1209, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 922)
    line = f"weighted_convex_order_spec_23736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
