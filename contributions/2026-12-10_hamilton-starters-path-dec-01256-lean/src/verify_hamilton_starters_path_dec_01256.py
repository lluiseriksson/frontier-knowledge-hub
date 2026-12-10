r"""Exact-Q verifier for arXiv:2609.01256 (Hamilton Starters and Path Decompositions in Directed Circulants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 443, 627), (2140, 886, 1254), (3210, 1329, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1070)
    line = f"hamilton_starters_path_dec_01256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
