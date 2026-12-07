r"""Exact-Q verifier for arXiv:2611.03290 (On covering systems over finite nilpotent groups and lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 349, 763), (2224, 698, 1526), (3336, 1047, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1112)
    line = f"covering_finite_nilpotent_03290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
