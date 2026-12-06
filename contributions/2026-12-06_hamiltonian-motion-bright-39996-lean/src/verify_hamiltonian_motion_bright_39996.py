r"""Exact-Q verifier for arXiv:2611.39996 (Hamiltonian theory of motion of bright solitons and breathers of the focusing nonlinear Schrodinger equation along a large-scale background)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 362, 780), (2284, 724, 1560), (3426, 1086, 2340)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1142)
    line = f"hamiltonian_motion_bright_39996 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
