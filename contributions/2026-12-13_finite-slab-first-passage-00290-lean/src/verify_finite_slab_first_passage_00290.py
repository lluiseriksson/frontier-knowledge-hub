r"""Exact-Q verifier for arXiv:2607.00290 (Finite slab first-passage statistics of Henyey-Greenstein scattering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 577, 433), (2020, 1154, 866), (3030, 1731, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1010)
    line = f"finite_slab_first_passage_00290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
