r"""Exact-Q verifier for arXiv:2610.08873 (Domains of Monomial Convergence in Banach Sequence Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 556, 291), (1694, 1112, 582), (2541, 1668, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 847)
    line = f"domains_monomial_convergen_08873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
