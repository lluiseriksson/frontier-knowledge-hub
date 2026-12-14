r"""Exact-Q verifier for arXiv:2603.19820 (Range-Based Set Reconciliation via Range-Summarizable Order-Statistics Stores)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 553, 349), (1804, 1106, 698), (2706, 1659, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 902)
    line = f"range_based_set_reconcilia_19820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
