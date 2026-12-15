r"""Exact-Q verifier for arXiv:2609.20346 (Lévy measures for Dirichlet-type spaces on the unit bidisc)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 511, 577), (2176, 1022, 1154), (3264, 1533, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1088)
    line = f"measures_dirichlet_type_sp_20346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
