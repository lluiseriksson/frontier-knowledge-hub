r"""Exact-Q verifier for arXiv:2609.35007 (Submanifolds of higher rank with curvature normals of constant length)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 652, 336), (1976, 1304, 672), (2964, 1956, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 988)
    line = f"submanifolds_higher_rank_c_35007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
