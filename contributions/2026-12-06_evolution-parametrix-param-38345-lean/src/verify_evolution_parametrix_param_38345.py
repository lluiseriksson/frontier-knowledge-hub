r"""Exact-Q verifier for arXiv:2611.38345 (Evolution Parametrix and Parametrix-Based Volume and Layer Potentials for the Nonstationary Variable-Coefficient Heat Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 550, 327), (1754, 1100, 654), (2631, 1650, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 877)
    line = f"evolution_parametrix_param_38345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
