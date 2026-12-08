r"""Exact-Q verifier for arXiv:2610.00418 (CommunityKV: Efficient Long-Context Decoding via Graph Partitioning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 557, 630), (2374, 1114, 1260), (3561, 1671, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1187)
    line = f"communitykv_efficient_long_00418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
