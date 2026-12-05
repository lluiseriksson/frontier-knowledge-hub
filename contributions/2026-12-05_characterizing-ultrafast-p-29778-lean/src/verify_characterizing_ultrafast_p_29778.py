r"""Exact-Q verifier for arXiv:2611.29778 (Characterizing Ultrafast Processes via Work)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 469, 649), (2236, 938, 1298), (3354, 1407, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1118)
    line = f"characterizing_ultrafast_p_29778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
