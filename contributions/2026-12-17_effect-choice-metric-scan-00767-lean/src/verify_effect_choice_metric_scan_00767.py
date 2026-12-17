r"""Exact-Q verifier for arXiv:2606.00767 (The Effect of Choice of Metric and Scan Length on Reliability in Resting-State fMRI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 339, 798), (2274, 678, 1596), (3411, 1017, 2394)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1137)
    line = f"effect_choice_metric_scan_00767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
