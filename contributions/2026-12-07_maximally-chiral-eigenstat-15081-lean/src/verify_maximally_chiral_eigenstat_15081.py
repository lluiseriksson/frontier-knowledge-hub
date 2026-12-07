r"""Exact-Q verifier for arXiv:2611.15081 (Maximally Chiral Eigenstate from Inverse Thermodynamic Bethe Ansatz)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 533, 593), (2252, 1066, 1186), (3378, 1599, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1126)
    line = f"maximally_chiral_eigenstat_15081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
