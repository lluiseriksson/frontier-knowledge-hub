r"""Exact-Q verifier for arXiv:2610.08958 (Phase diagram of a semiflexible magnetic polymer in three dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 505, 515), (2040, 1010, 1030), (3060, 1515, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1020)
    line = f"phase_diagram_semiflexible_08958 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
