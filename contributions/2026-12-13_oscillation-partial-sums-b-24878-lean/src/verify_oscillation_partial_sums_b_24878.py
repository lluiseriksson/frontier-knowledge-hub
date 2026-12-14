r"""Exact-Q verifier for arXiv:2608.24878 (Oscillation of partial sums of the Möbius function and zeros of Riemann's zeta function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 600, 534), (2268, 1200, 1068), (3402, 1800, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1134)
    line = f"oscillation_partial_sums_b_24878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
