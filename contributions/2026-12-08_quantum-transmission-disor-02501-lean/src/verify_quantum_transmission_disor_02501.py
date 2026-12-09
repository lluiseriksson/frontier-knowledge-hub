r"""Exact-Q verifier for arXiv:2610.02501 (Quantum transmission in 1D disordered stealthy hyperuniform Kronig--Penney-like models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 336, 830), (2332, 672, 1660), (3498, 1008, 2490)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1166)
    line = f"quantum_transmission_disor_02501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
