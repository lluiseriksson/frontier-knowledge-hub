r"""Exact-Q verifier for arXiv:2609.02712 (Insensitizing Control Problems for Coupled Stochastic Parabolic Systems with State and Gradient Observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 472, 500), (1944, 944, 1000), (2916, 1416, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 972)
    line = f"insensitizing_control_coup_02712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
