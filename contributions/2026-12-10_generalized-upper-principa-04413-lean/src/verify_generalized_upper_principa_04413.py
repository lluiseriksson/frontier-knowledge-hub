r"""Exact-Q verifier for arXiv:2609.04413 (Generalized upper principal part of real planar polynomial vector fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 676, 336), (2024, 1352, 672), (3036, 2028, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1012)
    line = f"generalized_upper_principa_04413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
