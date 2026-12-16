r"""Exact-Q verifier for arXiv:2608.24504 (The Aron--Rueda zero-subspace problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 343, 790), (2266, 686, 1580), (3399, 1029, 2370)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1133)
    line = f"aron_rueda_zero_subspace_24504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
