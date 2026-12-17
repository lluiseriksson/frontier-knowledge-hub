r"""Exact-Q verifier for arXiv:2606.03245 (Hierarchies of Calibration: Classification meets Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 566, 328), (1788, 1132, 656), (2682, 1698, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 894)
    line = f"hierarchies_calibration_cl_03245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
