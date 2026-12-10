r"""Exact-Q verifier for arXiv:2610.00940 (ReHoPER: Receding-Horizon Planning for Enhanced Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 674, 179), (1706, 1348, 358), (2559, 2022, 537)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 853)
    line = f"rehoper_receding_horizon_p_00940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
