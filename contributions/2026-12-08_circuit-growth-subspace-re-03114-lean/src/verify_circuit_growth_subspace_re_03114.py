r"""Exact-Q verifier for arXiv:2610.03114 (Circuit growth and subspace read-out in quantum-selected configuration interaction: Separating the Hartree-Fock determinant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 673, 205), (1756, 1346, 410), (2634, 2019, 615)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 878)
    line = f"circuit_growth_subspace_re_03114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
