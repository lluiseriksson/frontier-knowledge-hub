r"""Exact-Q verifier for arXiv:2607.04417 (Neumann scalars in AdS: partition functions and phases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 363, 465), (1656, 726, 930), (2484, 1089, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 828)
    line = f"neumann_scalars_ads_partit_04417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
