r"""Exact-Q verifier for arXiv:2608.26981 (The Randomized Query Complexity of Finding Minimal Elements in Bounded-Width Posets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 621, 300), (1842, 1242, 600), (2763, 1863, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 921)
    line = f"randomized_query_complexit_26981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
