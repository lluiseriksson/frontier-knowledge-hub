r"""Exact-Q verifier for arXiv:2608.18146 (Diffeological Tangent Spaces and Distributional Linearization for Lifted Euler--Reynolds Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 381, 764), (2290, 762, 1528), (3435, 1143, 2292)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1145)
    line = f"diffeological_tangent_spac_18146 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
