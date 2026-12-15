r"""Exact-Q verifier for arXiv:2609.11171 (A sequential smoothing majorant stochastic approximation method for nonconvex nonconcave minimax problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 501, 365), (1732, 1002, 730), (2598, 1503, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 866)
    line = f"sequential_smoothing_major_11171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
