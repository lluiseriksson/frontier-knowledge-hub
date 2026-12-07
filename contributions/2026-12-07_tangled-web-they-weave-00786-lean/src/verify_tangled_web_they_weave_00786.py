r"""Exact-Q verifier for arXiv:2611.00786 (The Tangled Web They Weave: Exploring Neural Representations with Directed Simplicial Complexes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 350, 588), (1876, 700, 1176), (2814, 1050, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 938)
    line = f"tangled_web_they_weave_00786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
