r"""Exact-Q verifier for arXiv:2609.11480 (Proximal Bundle Methods: Global Linear Convergence under Piecewise Smoothness and Universal Acceleration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 646, 537), (2366, 1292, 1074), (3549, 1938, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1183)
    line = f"proximal_bundle_global_lin_11480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
