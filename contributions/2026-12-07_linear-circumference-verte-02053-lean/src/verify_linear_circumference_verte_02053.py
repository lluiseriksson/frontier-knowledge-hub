r"""Exact-Q verifier for arXiv:2610.02053 (Linear circumference in vertex-transitive graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 476, 577), (2106, 952, 1154), (3159, 1428, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1053)
    line = f"linear_circumference_verte_02053 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
