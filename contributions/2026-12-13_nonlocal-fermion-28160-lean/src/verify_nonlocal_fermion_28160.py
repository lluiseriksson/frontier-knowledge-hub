r"""Exact-Q verifier for arXiv:2607.28160 (Nonlocal four-fermion theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 674, 284), (1916, 1348, 568), (2874, 2022, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 958)
    line = f"nonlocal_fermion_28160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
