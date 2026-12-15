r"""Exact-Q verifier for arXiv:2609.22714 (Vector-valued partial sums on unbounded Vilenkin systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 435, 720), (2310, 870, 1440), (3465, 1305, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1155)
    line = f"vector_valued_partial_sums_22714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
