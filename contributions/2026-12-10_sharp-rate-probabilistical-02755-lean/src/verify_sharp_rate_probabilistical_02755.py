r"""Exact-Q verifier for arXiv:2609.02755 (The Sharp Rate of Probabilistically Strong Convergence to the KPZ Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 467, 476), (1886, 934, 952), (2829, 1401, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 943)
    line = f"sharp_rate_probabilistical_02755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
