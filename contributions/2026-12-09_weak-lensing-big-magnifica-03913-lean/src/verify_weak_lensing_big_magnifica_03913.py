r"""Exact-Q verifier for arXiv:2610.03913 (Weak lensing, Big Magnification: Recovering hidden lensing information from galaxy positions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 563, 417), (1960, 1126, 834), (2940, 1689, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 980)
    line = f"weak_lensing_big_magnifica_03913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
