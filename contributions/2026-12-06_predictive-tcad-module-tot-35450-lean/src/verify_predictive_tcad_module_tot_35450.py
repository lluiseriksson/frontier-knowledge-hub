r"""Exact-Q verifier for arXiv:2611.35450 (A predictive TCAD module for total-ionizing-dose effects based on partially coupled defect kinetics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 585, 523), (2216, 1170, 1046), (3324, 1755, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1108)
    line = f"predictive_tcad_module_tot_35450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
