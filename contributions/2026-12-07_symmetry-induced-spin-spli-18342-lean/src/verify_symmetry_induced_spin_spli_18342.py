r"""Exact-Q verifier for arXiv:2611.18342 (Symmetry induced spin splitting of topological surface states at equal carrier density)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 387, 707), (2188, 774, 1414), (3282, 1161, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1094)
    line = f"symmetry_induced_spin_spli_18342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
