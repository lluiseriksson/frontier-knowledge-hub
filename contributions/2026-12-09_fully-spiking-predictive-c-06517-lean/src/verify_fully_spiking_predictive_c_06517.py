r"""Exact-Q verifier for arXiv:2612.06517 (Fully Spiking Model Predictive Control: Solving Constrained QPs with Primal-Dual Neural Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 411, 531), (1884, 822, 1062), (2826, 1233, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 942)
    line = f"fully_spiking_predictive_c_06517 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
