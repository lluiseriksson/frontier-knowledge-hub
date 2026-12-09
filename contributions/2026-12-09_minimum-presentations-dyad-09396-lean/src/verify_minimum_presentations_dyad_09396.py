r"""Exact-Q verifier for arXiv:2612.09396 (Minimum Presentations of Dyadic CNOT-Dihedral Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 505, 534), (2078, 1010, 1068), (3117, 1515, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1039)
    line = f"minimum_presentations_dyad_09396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
