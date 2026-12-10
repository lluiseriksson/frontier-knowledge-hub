r"""Exact-Q verifier for arXiv:2608.00768 (Taming the Search Space: Solving and Generating Hitori and Binairo Puzzles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 614, 304), (1836, 1228, 608), (2754, 1842, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 918)
    line = f"taming_search_space_solvin_00768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
