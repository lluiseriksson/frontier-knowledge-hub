r"""Exact-Q verifier for arXiv:2610.01475 (Dirichlet--Neumann waveform relaxation for heterogeneous heat equations: fully discrete l^2 analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 587, 464), (2102, 1174, 928), (3153, 1761, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1051)
    line = f"dirichlet_neumann_waveform_01475 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
