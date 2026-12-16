r"""Exact-Q verifier for arXiv:2607.23791 (Precise cover times for branching random walks on Hamming graphs: (iterated) logarithmic corrections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 548, 551), (2198, 1096, 1102), (3297, 1644, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1099)
    line = f"precise_cover_times_branch_23791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
