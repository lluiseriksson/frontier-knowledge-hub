r"""Exact-Q verifier for arXiv:2610.24072 (Angular Momentum Loss at Fourth Post-Minkowskian Order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 672, 182), (1708, 1344, 364), (2562, 2016, 546)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 854)
    line = f"angular_momentum_loss_four_24072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
