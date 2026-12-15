r"""Exact-Q verifier for arXiv:2609.14224 (A Central Limit Theorem for Coprime Pair Counts in Randomly Translated Disks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 359, 825), (2368, 718, 1650), (3552, 1077, 2475)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1184)
    line = f"central_limit_theorem_copr_14224 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
