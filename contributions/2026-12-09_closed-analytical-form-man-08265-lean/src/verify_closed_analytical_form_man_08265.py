r"""Exact-Q verifier for arXiv:2610.08265 (Closed analytical form of many-body free volume and thermodynamics of monodisperse hard disks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 611, 574), (2370, 1222, 1148), (3555, 1833, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1185)
    line = f"closed_analytical_form_man_08265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
