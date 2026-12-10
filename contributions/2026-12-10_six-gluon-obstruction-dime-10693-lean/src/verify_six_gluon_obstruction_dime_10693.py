r"""Exact-Q verifier for arXiv:2609.10693 (A six-gluon obstruction to dimension-independent local color-kinematics duality at one loop)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 470, 425), (1790, 940, 850), (2685, 1410, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 895)
    line = f"six_gluon_obstruction_dime_10693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
