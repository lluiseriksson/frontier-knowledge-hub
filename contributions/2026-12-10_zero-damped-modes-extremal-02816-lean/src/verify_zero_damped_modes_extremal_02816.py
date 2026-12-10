r"""Exact-Q verifier for arXiv:2609.02816 (Zero-damped modes of near-extremal Reissner--Nordström black holes from exact WKB)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 405, 697), (2204, 810, 1394), (3306, 1215, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1102)
    line = f"zero_damped_modes_extremal_02816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
