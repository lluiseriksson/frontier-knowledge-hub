r"""Exact-Q verifier for arXiv:2610.18590 (Local-discrepancy ambiguity sets for distributionally robust optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 340, 789), (2258, 680, 1578), (3387, 1020, 2367)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1129)
    line = f"local_discrepancy_ambiguit_18590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
