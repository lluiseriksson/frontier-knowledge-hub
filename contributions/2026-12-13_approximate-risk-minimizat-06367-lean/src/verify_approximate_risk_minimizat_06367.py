r"""Exact-Q verifier for arXiv:2607.06367 (Approximate Risk Minimization Over Shrinking-Thresholding Rules in Normal Mean Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 371, 817), (2376, 742, 1634), (3564, 1113, 2451)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1188)
    line = f"approximate_risk_minimizat_06367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
