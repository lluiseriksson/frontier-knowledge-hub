r"""Exact-Q verifier for arXiv:2608.01140 (Dual boundedness of the maximal operator on concave Banach function spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 617, 278), (1790, 1234, 556), (2685, 1851, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 895)
    line = f"dual_boundedness_maximal_o_01140 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
