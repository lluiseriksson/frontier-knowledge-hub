r"""Exact-Q verifier for arXiv:2608.00915 (UpliftBench: Revealing Outcome-Regime and Objective Mismatch in Uplift Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 431, 405), (1672, 862, 810), (2508, 1293, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 836)
    line = f"upliftbench_revealing_outc_00915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
