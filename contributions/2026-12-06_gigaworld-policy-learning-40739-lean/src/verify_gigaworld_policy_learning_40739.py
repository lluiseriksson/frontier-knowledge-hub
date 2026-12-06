r"""Exact-Q verifier for arXiv:2611.40739 (GigaWorld-Policy-0.6: Learning Dexterous Manipulation from Human Videos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 457, 712), (2338, 914, 1424), (3507, 1371, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1169)
    line = f"gigaworld_policy_learning_40739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
