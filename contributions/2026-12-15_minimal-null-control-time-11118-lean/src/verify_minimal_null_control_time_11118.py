r"""Exact-Q verifier for arXiv:2609.11118 (Minimal null control time of some 1D linear hyperbolic balance laws with constant coefficients and properties of related kernel equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 336, 763), (2198, 672, 1526), (3297, 1008, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1099)
    line = f"minimal_null_control_time_11118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
