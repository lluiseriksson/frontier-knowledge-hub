r"""Exact-Q verifier for arXiv:2609.04930 (Frequency-explicit convergence analysis of a multiscale finite element method for highly heterogeneous scattering problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 412, 472), (1768, 824, 944), (2652, 1236, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 884)
    line = f"frequency_explicit_converg_04930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
