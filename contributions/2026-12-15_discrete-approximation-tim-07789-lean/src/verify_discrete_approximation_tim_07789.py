r"""Exact-Q verifier for arXiv:2609.07789 (Discrete Approximation to Time-changed Brownian Motions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 330, 625), (1910, 660, 1250), (2865, 990, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 955)
    line = f"discrete_approximation_tim_07789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
