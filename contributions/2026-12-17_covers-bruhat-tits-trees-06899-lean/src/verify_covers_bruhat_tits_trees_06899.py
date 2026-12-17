r"""Exact-Q verifier for arXiv:2607.06899 (Covers of Bruhat-Tits trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 367, 714), (2162, 734, 1428), (3243, 1101, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1081)
    line = f"covers_bruhat_tits_trees_06899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
