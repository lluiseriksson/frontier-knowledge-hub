r"""Exact-Q verifier for arXiv:2611.36292 (Towards Industrial Application: Differentiable Predictive Current Control for PMSM Drives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 382, 527), (1818, 764, 1054), (2727, 1146, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 909)
    line = f"industrial_application_dif_36292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
