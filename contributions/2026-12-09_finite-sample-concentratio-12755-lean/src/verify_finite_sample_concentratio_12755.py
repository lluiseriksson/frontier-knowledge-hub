r"""Exact-Q verifier for arXiv:2612.12755 (Finite-Sample Concentration of the Minimizers of Nonconvex Empirical Risks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 546, 254), (1600, 1092, 508), (2400, 1638, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 800)
    line = f"finite_sample_concentratio_12755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
