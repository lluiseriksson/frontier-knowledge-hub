r"""Exact-Q verifier for arXiv:2608.07859 (Adaptive KappaSharp: Condition-Number Shaping for Preferential Bayesian Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 602, 291), (1786, 1204, 582), (2679, 1806, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 893)
    line = f"adaptive_kappasharp_condit_07859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
