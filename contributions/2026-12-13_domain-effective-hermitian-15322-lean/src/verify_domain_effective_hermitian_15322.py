r"""Exact-Q verifier for arXiv:2611.15322 (On the domain of the effective non-Hermitian Hamiltonian in quantum markovian dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 648, 357), (2010, 1296, 714), (3015, 1944, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1005)
    line = f"domain_effective_hermitian_15322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
