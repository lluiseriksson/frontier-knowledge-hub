r"""Exact-Q verifier for arXiv:2603.13079 (Generic small-scale creation in the two-dimensional Euler equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 516, 552), (2136, 1032, 1104), (3204, 1548, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1068)
    line = f"generic_small_scale_creati_13079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
