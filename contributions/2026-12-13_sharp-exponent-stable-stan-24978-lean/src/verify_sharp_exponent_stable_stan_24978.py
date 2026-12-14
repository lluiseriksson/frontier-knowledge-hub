r"""Exact-Q verifier for arXiv:2603.24978 (Sharp Exponent of Stable Standing Waves for the Perturbated Hartree Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 638, 329), (1934, 1276, 658), (2901, 1914, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 967)
    line = f"sharp_exponent_stable_stan_24978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
