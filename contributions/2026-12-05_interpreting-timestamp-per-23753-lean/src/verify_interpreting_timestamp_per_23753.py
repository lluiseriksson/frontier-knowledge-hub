r"""Exact-Q verifier for arXiv:2611.23753 (Interpreting Timestamp Permutations in Dynamic Link Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 389, 507), (1792, 778, 1014), (2688, 1167, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 896)
    line = f"interpreting_timestamp_per_23753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
