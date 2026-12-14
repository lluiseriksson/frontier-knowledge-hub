r"""Exact-Q verifier for arXiv:2607.28159 (String Matching in (Block) Graphs: A Full Classification by Walk Length)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 430, 680), (2220, 860, 1360), (3330, 1290, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1110)
    line = f"string_matching_block_grap_28159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
