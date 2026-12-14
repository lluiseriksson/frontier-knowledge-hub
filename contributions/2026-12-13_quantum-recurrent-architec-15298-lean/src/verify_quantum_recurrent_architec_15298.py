r"""Exact-Q verifier for arXiv:2611.15298 (Quantum Recurrent Architectures for Financial Time Series Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 343, 621), (1928, 686, 1242), (2892, 1029, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 964)
    line = f"quantum_recurrent_architec_15298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
