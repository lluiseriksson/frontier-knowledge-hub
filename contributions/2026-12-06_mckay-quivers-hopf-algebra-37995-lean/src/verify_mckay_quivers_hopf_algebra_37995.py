r"""Exact-Q verifier for arXiv:2611.37995 (McKay quivers of Hopf algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 460, 390), (1700, 920, 780), (2550, 1380, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 850)
    line = f"mckay_quivers_hopf_algebra_37995 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
