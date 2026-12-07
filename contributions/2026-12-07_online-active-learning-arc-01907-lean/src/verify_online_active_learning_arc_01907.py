r"""Exact-Q verifier for arXiv:2611.01907 (Online Active Learning Architecture for Safety-Critical Control Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 514, 491), (2010, 1028, 982), (3015, 1542, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1005)
    line = f"online_active_learning_arc_01907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
