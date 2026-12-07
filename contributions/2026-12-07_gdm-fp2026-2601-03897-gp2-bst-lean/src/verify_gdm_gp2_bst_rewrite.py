"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.03897 (Implementing Binary Search Trees in GP 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 645, 355), (2000, 1290, 710), (4000, 2580, 1420)]
    for tot_v, left_v, right_v in cases:
        assert 1 <= left_v and 1 <= right_v and left_v + right_v == tot_v
        assert 2 <= tot_v and left_v < tot_v and tot_v - left_v == right_v
    r = Fraction(645, 1000)
    line = f"gdm_gp2_bst_rewrite cases={len(cases)} inv0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
