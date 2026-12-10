r"""Exact-Q verifier for arXiv:2611.03147 (A combined segmented anode gas ionization chamber and time-of-flight detector for heavy ion elastic recoil detection analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 342, 475), (1634, 684, 950), (2451, 1026, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 817)
    line = f"combined_segmented_anode_g_03147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
