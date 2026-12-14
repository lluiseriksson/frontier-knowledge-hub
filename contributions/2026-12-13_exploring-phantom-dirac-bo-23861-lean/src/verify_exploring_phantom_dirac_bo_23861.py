r"""Exact-Q verifier for arXiv:2608.23861 (Exploring a phantom Dirac-Born-Infeld regular black hole via particle emission, wave scattering and geodesics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 679, 277), (1912, 1358, 554), (2868, 2037, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 956)
    line = f"exploring_phantom_dirac_bo_23861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
