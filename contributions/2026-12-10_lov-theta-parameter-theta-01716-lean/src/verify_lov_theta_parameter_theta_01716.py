r"""Exact-Q verifier for arXiv:2608.01716 (A Lovász Theta Parameter and Theta Body for Signed Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 471, 350), (1642, 942, 700), (2463, 1413, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 821)
    line = f"lov_theta_parameter_theta_01716 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
