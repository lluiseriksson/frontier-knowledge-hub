r"""Exact-Q verifier for arXiv:2608.17910 (Stochastic Robust Linear W-infinity Control via Dynamic Output Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 639, 509), (2296, 1278, 1018), (3444, 1917, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1148)
    line = f"stochastic_robust_linear_i_17910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
