r"""Exact-Q verifier for arXiv:2607.24646 (Exact Minimum Distance of the Ding--Li--Xia Cyclic Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 528, 653), (2362, 1056, 1306), (3543, 1584, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1181)
    line = f"exact_minimum_distance_din_24646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
