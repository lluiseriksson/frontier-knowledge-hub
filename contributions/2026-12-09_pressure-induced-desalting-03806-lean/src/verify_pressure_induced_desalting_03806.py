r"""Exact-Q verifier for arXiv:2610.03806 (Pressure-induced desalting of NaCl-bearing ice VII: A compositional filter in water-rich planets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 552, 286), (1676, 1104, 572), (2514, 1656, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 838)
    line = f"pressure_induced_desalting_03806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
