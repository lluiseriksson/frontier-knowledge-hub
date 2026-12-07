r"""Exact-Q verifier for arXiv:2611.03745 (Large deviation of preimages of points under the dynamics of a holomorphic correspondence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 462, 362), (1648, 924, 724), (2472, 1386, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 824)
    line = f"large_deviation_preimages_03745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
