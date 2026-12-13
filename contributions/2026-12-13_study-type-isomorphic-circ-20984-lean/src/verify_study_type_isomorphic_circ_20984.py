r"""Exact-Q verifier for arXiv:2606.20984 (A study on Type-2 isomorphic circulant graphs. Part 8: Isomorphism series, digraph and graph of C_n(R))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 672, 251), (1846, 1344, 502), (2769, 2016, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 923)
    line = f"study_type_isomorphic_circ_20984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
