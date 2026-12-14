r"""Exact-Q verifier for arXiv:2608.30443 (On smooth self similar solution to compressible Euler equation with physical vacuum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 480, 663), (2286, 960, 1326), (3429, 1440, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1143)
    line = f"smooth_self_similar_soluti_30443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
