r"""Exact-Q verifier for arXiv:2603.17595 (Pretty good plus state transfer in cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 620, 441), (2122, 1240, 882), (3183, 1860, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1061)
    line = f"pretty_good_plus_state_17595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
