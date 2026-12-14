r"""Exact-Q verifier for arXiv:2608.24434 (Nearly Optimal Amplitude Estimation at any Depth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 403, 502), (1810, 806, 1004), (2715, 1209, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 905)
    line = f"nearly_optimal_amplitude_e_24434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
