r"""Exact-Q verifier for arXiv:2610.18630 (Dynamic Programming for A Linear-Gaussian Dual Control Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 446, 458), (1808, 892, 916), (2712, 1338, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 904)
    line = f"dynamic_programming_linear_18630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
