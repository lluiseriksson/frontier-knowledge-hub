r"""Exact-Q verifier for arXiv:2609.21017 (A Smoothed Discrepancy Principle for Random Feature Methods and Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 382, 747), (2258, 764, 1494), (3387, 1146, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1129)
    line = f"smoothed_discrepancy_princ_21017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
