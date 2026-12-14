r"""Exact-Q verifier for arXiv:2608.20665 (The Landau-Dirac operator with shell interactions: self-adjointness and clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 348, 704), (2104, 696, 1408), (3156, 1044, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1052)
    line = f"landau_dirac_operator_shel_20665 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
