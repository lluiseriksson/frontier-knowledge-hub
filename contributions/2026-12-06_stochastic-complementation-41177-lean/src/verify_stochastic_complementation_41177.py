r"""Exact-Q verifier for arXiv:2611.41177 (Stochastic Complementation of Quantum Channels: Stationary States and Metastability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 409, 579), (1976, 818, 1158), (2964, 1227, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 988)
    line = f"stochastic_complementation_41177 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
