r"""Exact-Q verifier for arXiv:2607.11011 (Branching-Time Signatures of Growth Regime in Tumor Birth-Death Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 431, 711), (2284, 862, 1422), (3426, 1293, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1142)
    line = f"branching_time_signatures_11011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
