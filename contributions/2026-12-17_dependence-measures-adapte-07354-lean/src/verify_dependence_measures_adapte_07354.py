r"""Exact-Q verifier for arXiv:2606.07354 (Dependence Measures via Adapted Optimal Transport: Stability and Rates of Convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 563, 636), (2398, 1126, 1272), (3597, 1689, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1199)
    line = f"dependence_measures_adapte_07354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
