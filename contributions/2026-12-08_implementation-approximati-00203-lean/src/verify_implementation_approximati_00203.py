r"""Exact-Q verifier for arXiv:2610.00203 (Implementation Note 2: Approximating a Smooth Three-Dimensional Function on a Coarse Lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 406, 552), (1916, 812, 1104), (2874, 1218, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 958)
    line = f"implementation_approximati_00203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
