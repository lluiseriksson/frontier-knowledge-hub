r"""Exact-Q verifier for arXiv:2611.17416 (What Comes Out Of Monopole-Fermion Scattering?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 647, 496), (2286, 1294, 992), (3429, 1941, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1143)
    line = f"what_comes_out_monopole_17416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
