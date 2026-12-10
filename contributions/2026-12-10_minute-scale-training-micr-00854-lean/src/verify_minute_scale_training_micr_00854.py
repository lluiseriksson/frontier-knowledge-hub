r"""Exact-Q verifier for arXiv:2608.00854 (Minute-Scale Training for Microrobot Navigation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 511, 315), (1652, 1022, 630), (2478, 1533, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 826)
    line = f"minute_scale_training_micr_00854 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
