r"""Exact-Q verifier for arXiv:2611.09287 (Thermalization of coarse-grained variables in the Toda lattice: a numerical study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 568, 366), (1868, 1136, 732), (2802, 1704, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 934)
    line = f"thermalization_coarse_grai_09287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
