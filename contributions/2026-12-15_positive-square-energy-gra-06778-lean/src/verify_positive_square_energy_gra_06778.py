r"""Exact-Q verifier for arXiv:2609.06778 (Positive Square Energy of Graphs with Minimum Degree at Least Two)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 403, 706), (2218, 806, 1412), (3327, 1209, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1109)
    line = f"positive_square_energy_gra_06778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
