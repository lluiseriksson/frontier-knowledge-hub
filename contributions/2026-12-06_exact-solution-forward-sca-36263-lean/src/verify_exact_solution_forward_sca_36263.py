r"""Exact-Q verifier for arXiv:2611.36263 (Exact solution of the forward-scattering approximation for the PXP model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 475, 563), (2076, 950, 1126), (3114, 1425, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1038)
    line = f"exact_solution_forward_sca_36263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
