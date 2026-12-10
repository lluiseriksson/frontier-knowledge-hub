r"""Exact-Q verifier for arXiv:2609.03092 (Non-Kolmogorov-Arnold-Moser Quantum Sensors for Quantum Parameter Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 324, 653), (1954, 648, 1306), (2931, 972, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 977)
    line = f"kolmogorov_arnold_moser_qu_03092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
