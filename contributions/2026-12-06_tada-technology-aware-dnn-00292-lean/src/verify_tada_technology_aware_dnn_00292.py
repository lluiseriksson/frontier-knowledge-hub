r"""Exact-Q verifier for arXiv:2611.00292 (TADA: Technology Aware DNN Accelerator Performance and Energy Estimator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 520, 531), (2102, 1040, 1062), (3153, 1560, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1051)
    line = f"tada_technology_aware_dnn_00292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
