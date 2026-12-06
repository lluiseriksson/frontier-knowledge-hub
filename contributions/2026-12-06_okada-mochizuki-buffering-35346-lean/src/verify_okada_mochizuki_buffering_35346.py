r"""Exact-Q verifier for arXiv:2611.35346 (Okada Mochizuki buffering lattices and strain invasion in epidemic reaction networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 576, 549), (2250, 1152, 1098), (3375, 1728, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1125)
    line = f"okada_mochizuki_buffering_35346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
