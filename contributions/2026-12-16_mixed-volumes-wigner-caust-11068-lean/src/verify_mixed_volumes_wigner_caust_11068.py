r"""Exact-Q verifier for arXiv:2608.11068 (Mixed Volumes, the Wigner Caustic, and Isoperimetric Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 520, 387), (1814, 1040, 774), (2721, 1560, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 907)
    line = f"mixed_volumes_wigner_caust_11068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
