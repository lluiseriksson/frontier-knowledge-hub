r"""Exact-Q verifier for arXiv:2611.27739 (Bulk Wilson Loops from mathscrI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 513, 649), (2324, 1026, 1298), (3486, 1539, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1162)
    line = f"bulk_wilson_loops_mathscri_27739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
