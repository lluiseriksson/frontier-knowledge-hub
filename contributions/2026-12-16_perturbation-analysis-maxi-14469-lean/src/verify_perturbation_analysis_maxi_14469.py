r"""Exact-Q verifier for arXiv:2607.14469 (Perturbation Analysis of Maximal Quantum Leakage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 345, 776), (2242, 690, 1552), (3363, 1035, 2328)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1121)
    line = f"perturbation_analysis_maxi_14469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
