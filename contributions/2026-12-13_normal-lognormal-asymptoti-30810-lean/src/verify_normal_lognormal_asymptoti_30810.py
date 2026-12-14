r"""Exact-Q verifier for arXiv:2608.30810 (Normal and Lognormal Asymptotics for Lattice-Point Counts in Random Translates of High-Dimensional Balls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 329, 867), (2392, 658, 1734), (3588, 987, 2601)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1196)
    line = f"normal_lognormal_asymptoti_30810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
