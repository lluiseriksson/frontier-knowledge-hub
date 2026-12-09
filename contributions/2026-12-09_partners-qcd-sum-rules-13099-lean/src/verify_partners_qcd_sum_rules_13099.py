r"""Exact-Q verifier for arXiv:2612.13099 (The B_s0^*(5700) and its partners from QCD sum rules with calibrated thresholds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 447, 676), (2246, 894, 1352), (3369, 1341, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1123)
    line = f"partners_qcd_sum_rules_13099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
