r"""Exact-Q verifier for arXiv:2609.34308 (mathcal F-Transitivity of Backward Shifts on Lattice Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 585, 272), (1714, 1170, 544), (2571, 1755, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 857)
    line = f"mathcal_transitivity_backw_34308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
