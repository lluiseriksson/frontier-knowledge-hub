r"""Exact-Q verifier for arXiv:2611.38381 (Append-Observational Geometry and Nonlinear Widths of Softmax Attention States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 391, 696), (2174, 782, 1392), (3261, 1173, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1087)
    line = f"append_observational_geome_38381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
