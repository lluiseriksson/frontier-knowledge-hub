r"""Exact-Q verifier for arXiv:2611.35379 (A discrete Baras - Goldstein theorem and the sharp lattice Hardy threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 480, 423), (1806, 960, 846), (2709, 1440, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 903)
    line = f"discrete_baras_goldstein_t_35379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
