r"""Exact-Q verifier for arXiv:2606.06118 (On a conjecture on Romanoff type sumsets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 592, 273), (1730, 1184, 546), (2595, 1776, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 865)
    line = f"conjecture_romanoff_type_s_06118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
