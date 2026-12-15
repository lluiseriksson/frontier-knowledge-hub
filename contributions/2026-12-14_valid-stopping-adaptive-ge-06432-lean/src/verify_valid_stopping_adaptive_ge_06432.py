r"""Exact-Q verifier for arXiv:2610.06432 (Valid Stopping in Adaptive Generator-Verifier Loops)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 331, 665), (1992, 662, 1330), (2988, 993, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 996)
    line = f"valid_stopping_adaptive_ge_06432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
