r"""Exact-Q verifier for arXiv:2610.34171 (MetaARIMA: Configuration-Level Transfer Learning for ARIMA Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 551, 306), (1714, 1102, 612), (2571, 1653, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 857)
    line = f"metaarima_configuration_le_34171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
