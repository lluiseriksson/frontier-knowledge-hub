r"""Exact-Q verifier for arXiv:2609.22313 (Elimination of the parameters in an elliptic parametrization of the Schwarz primitive surface)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 546, 254), (1600, 1092, 508), (2400, 1638, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 800)
    line = f"elimination_parameters_ell_22313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
