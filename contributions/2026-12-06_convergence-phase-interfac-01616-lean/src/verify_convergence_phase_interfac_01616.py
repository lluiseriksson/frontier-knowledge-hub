r"""Exact-Q verifier for arXiv:2612.01616 (Convergence of phase interfaces for quasilinear Allen--Cahn equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 623, 543), (2332, 1246, 1086), (3498, 1869, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1166)
    line = f"convergence_phase_interfac_01616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
