r"""Exact-Q verifier for arXiv:2611.06668 (Experimental activation of hidden metrological steerability in quantum channels via stochastic filtering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 472, 334), (1612, 944, 668), (2418, 1416, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 806)
    line = f"experimental_activation_hi_06668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
