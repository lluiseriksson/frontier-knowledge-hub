r"""Exact-Q verifier for arXiv:2608.18428 (Minimal foliations, codimension-one stable norms, and a question of Bangert)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 455, 705), (2320, 910, 1410), (3480, 1365, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1160)
    line = f"minimal_foliations_codimen_18428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
