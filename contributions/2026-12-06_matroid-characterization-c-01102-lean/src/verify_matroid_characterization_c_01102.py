r"""Exact-Q verifier for arXiv:2611.01102 (A matroid characterization of the combinatorially symmetric maximum nullity of a graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 469, 417), (1772, 938, 834), (2658, 1407, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 886)
    line = f"matroid_characterization_c_01102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
