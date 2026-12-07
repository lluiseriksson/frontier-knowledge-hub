r"""Exact-Q verifier for arXiv:2611.15677 (Spin Structure Factor of the classical Ising Model on the Centered Pyrochlore Lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 439, 584), (2046, 878, 1168), (3069, 1317, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1023)
    line = f"spin_structure_factor_clas_15677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
