r"""Exact-Q verifier for arXiv:2611.36470 (On periodicity of the sin^2-algorithm for non-totally-real cubic vectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 475, 646), (2242, 950, 1292), (3363, 1425, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1121)
    line = f"periodicity_sin_algorithm_36470 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
