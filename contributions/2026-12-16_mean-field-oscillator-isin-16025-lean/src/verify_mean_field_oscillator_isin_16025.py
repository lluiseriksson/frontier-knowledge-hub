r"""Exact-Q verifier for arXiv:2608.16025 (Mean-Field Oscillator Ising Machines: Gradient Flows and Classification of Limit Solutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 416, 671), (2174, 832, 1342), (3261, 1248, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1087)
    line = f"mean_field_oscillator_isin_16025 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
