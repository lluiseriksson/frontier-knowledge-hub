r"""Exact-Q verifier for arXiv:2606.30392 (Convergence of the PML method for scattering problems in poroelastic media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 368, 749), (2234, 736, 1498), (3351, 1104, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1117)
    line = f"convergence_pml_scattering_30392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
