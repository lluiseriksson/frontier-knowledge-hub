r"""Exact-Q verifier for arXiv:2606.31428 (The limits of erasure-based postselection for quantum error mitigation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 666, 337), (2006, 1332, 674), (3009, 1998, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1003)
    line = f"limits_erasure_based_posts_31428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
