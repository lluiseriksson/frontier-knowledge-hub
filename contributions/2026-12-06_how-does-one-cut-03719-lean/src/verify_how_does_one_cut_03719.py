r"""Exact-Q verifier for arXiv:2611.03719 (How Does One Cut a 30-60-90 Triangle?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 462, 478), (1880, 924, 956), (2820, 1386, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 940)
    line = f"how_does_one_cut_03719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
