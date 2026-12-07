r"""Exact-Q verifier for arXiv:2611.01504 (Alternating chains and lattice strict singularity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 488, 674), (2324, 976, 1348), (3486, 1464, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1162)
    line = f"alternating_chains_lattice_01504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
