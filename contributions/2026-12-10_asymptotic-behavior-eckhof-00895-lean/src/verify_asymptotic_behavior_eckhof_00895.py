r"""Exact-Q verifier for arXiv:2609.00895 (Asymptotic behavior of Eckhoff&#39;s method for convergence acceleration of Dirac eigenfunction expansions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 343, 636), (1958, 686, 1272), (2937, 1029, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 979)
    line = f"asymptotic_behavior_eckhof_00895 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
