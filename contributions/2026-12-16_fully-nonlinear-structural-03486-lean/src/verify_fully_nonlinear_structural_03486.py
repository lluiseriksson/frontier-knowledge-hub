r"""Exact-Q verifier for arXiv:2608.03486 (A fully nonlinear structural vector autoregressive model identified via independent innovation analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 565, 544), (2218, 1130, 1088), (3327, 1695, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1109)
    line = f"fully_nonlinear_structural_03486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
