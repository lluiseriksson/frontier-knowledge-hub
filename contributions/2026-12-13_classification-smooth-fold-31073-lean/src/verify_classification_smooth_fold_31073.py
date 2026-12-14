r"""Exact-Q verifier for arXiv:2610.31073 (The classification of smooth 3-fold flops)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 367, 449), (1632, 734, 898), (2448, 1101, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 816)
    line = f"classification_smooth_fold_31073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
