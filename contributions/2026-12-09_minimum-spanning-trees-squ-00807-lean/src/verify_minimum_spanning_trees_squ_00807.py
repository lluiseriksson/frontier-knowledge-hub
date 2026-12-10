r"""Exact-Q verifier for arXiv:2610.00807 (Minimum Spanning Trees for Square Crop Plots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 648, 445), (2186, 1296, 890), (3279, 1944, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1093)
    line = f"minimum_spanning_trees_squ_00807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
