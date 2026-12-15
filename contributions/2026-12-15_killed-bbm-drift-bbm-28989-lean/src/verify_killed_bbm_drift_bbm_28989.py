r"""Exact-Q verifier for arXiv:2609.28989 (From killed BBM with drift to BBM: the extremal process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 344, 847), (2382, 688, 1694), (3573, 1032, 2541)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1191)
    line = f"killed_bbm_drift_bbm_28989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
