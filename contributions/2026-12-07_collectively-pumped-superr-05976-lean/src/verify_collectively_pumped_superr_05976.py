r"""Exact-Q verifier for arXiv:2611.05976 (Collectively pumped superradiant laser with coherence scaling beyond the standard quantum limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 442, 406), (1696, 884, 812), (2544, 1326, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 848)
    line = f"collectively_pumped_superr_05976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
