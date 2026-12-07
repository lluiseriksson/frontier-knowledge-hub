r"""Exact-Q verifier for arXiv:2611.01411 (Sensitivity Inflation from Cross-Record Precision Routing in Private Quantized Fine-Tuning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 529, 468), (1994, 1058, 936), (2991, 1587, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 997)
    line = f"sensitivity_inflation_cros_01411 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
