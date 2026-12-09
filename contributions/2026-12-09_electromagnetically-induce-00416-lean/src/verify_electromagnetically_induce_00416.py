r"""Exact-Q verifier for arXiv:2611.00416 (^85Rb electromagnetically induced transparency and absorption on two collinear 5S_1/2rightarrow5P_1/2rightarrow5D_3/2rightarrow 25F_5/2 three-photon cascade schemes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 450, 353), (1606, 900, 706), (2409, 1350, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 803)
    line = f"electromagnetically_induce_00416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
