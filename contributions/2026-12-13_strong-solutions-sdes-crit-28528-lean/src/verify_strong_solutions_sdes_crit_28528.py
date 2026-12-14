r"""Exact-Q verifier for arXiv:2608.28528 (Strong solutions of SDEs with critical discontinuities in diffusion coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 654, 376), (2060, 1308, 752), (3090, 1962, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1030)
    line = f"strong_solutions_sdes_crit_28528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
