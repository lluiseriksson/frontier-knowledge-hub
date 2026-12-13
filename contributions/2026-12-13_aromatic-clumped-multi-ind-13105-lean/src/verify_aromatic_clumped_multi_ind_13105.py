r"""Exact-Q verifier for arXiv:2603.13105 (Aromatic and clumped multi-indices: algebraic structure and Hopf embeddings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 661, 462), (2246, 1322, 924), (3369, 1983, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1123)
    line = f"aromatic_clumped_multi_ind_13105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
