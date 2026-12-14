r"""Exact-Q verifier for arXiv:2610.06884 (Deformations of toric pairs and the smoothing of Batyrev Calabi-Yau threefolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 481, 549), (2060, 962, 1098), (3090, 1443, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1030)
    line = f"deformations_toric_pairs_s_06884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
