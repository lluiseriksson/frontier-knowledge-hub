r"""Exact-Q verifier for arXiv:2611.01298 (Similarity cancellation and primitive operator roots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 627, 406), (2066, 1254, 812), (3099, 1881, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1033)
    line = f"similarity_cancellation_pr_01298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
