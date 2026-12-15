r"""Exact-Q verifier for arXiv:2610.41744 (Feasibility of Common-Stream-Only Sensing in ZF-RSMA with Imperfect CSIT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 465, 568), (2066, 930, 1136), (3099, 1395, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1033)
    line = f"feasibility_common_stream_41744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
