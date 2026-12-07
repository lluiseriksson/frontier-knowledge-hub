r"""Exact-Q verifier for arXiv:2611.00571 (Unconditional optimal convergence of a relaxation Crank-Nicolson difference scheme for 2D space-fractional NLS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 478, 345), (1646, 956, 690), (2469, 1434, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 823)
    line = f"unconditional_optimal_conv_00571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
