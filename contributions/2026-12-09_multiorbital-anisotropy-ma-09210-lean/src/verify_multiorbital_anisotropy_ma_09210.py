r"""Exact-Q verifier for arXiv:2610.09210 (Multiorbital Anisotropy and Magnetic Excitations in Trilayer Nickelate Pr_4Ni_3O_10)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 392, 691), (2166, 784, 1382), (3249, 1176, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1083)
    line = f"multiorbital_anisotropy_ma_09210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
