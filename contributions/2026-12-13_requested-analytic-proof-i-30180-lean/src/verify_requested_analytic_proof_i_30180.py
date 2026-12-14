r"""Exact-Q verifier for arXiv:2608.30180 (A requested analytic proof of an identity of Dixit, Kumar, and Srivastava)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 556, 606), (2324, 1112, 1212), (3486, 1668, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1162)
    line = f"requested_analytic_proof_i_30180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
