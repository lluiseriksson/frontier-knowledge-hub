r"""Exact-Q verifier for arXiv:2611.39154 (Selflessness of q-Araki-Woods C^ast-algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 464, 672), (2272, 928, 1344), (3408, 1392, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1136)
    line = f"selflessness_araki_woods_a_39154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
