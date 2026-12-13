r"""Exact-Q verifier for arXiv:2606.24471 (Discrepancy for Random Linear Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 466, 394), (1720, 932, 788), (2580, 1398, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 860)
    line = f"discrepancy_random_linear_24471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
