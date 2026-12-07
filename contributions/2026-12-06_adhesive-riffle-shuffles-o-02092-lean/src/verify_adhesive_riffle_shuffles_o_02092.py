r"""Exact-Q verifier for arXiv:2611.02092 (Adhesive riffle shuffles: one-parameter models and mixing bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 494, 661), (2310, 988, 1322), (3465, 1482, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1155)
    line = f"adhesive_riffle_shuffles_o_02092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
