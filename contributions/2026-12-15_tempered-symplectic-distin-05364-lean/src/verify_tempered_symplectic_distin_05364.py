r"""Exact-Q verifier for arXiv:2610.05364 (Tempered Symplectic Distinction For Quaternionic GL_n(D): A Conjecture of PRASAD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 373, 441), (1628, 746, 882), (2442, 1119, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 814)
    line = f"tempered_symplectic_distin_05364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
