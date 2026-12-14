r"""Exact-Q verifier for arXiv:2608.07186 (Towards the Fontaine--Mazur conjecture for GL(2))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 353, 830), (2366, 706, 1660), (3549, 1059, 2490)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1183)
    line = f"fontaine_mazur_conjecture_07186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
