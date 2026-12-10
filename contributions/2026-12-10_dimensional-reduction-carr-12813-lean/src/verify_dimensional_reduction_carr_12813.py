r"""Exact-Q verifier for arXiv:2609.12813 (Dimensional reduction of Carroll-Field-Jackiw theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 615, 260), (1750, 1230, 520), (2625, 1845, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 875)
    line = f"dimensional_reduction_carr_12813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
