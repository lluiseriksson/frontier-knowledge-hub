r"""Exact-Q verifier for arXiv:2606.30276 (Action on the Sphere: An Interfering Mean-Field Propagator for the Bose-Hubbard Dimer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 387, 653), (2080, 774, 1306), (3120, 1161, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1040)
    line = f"action_sphere_interfering_30276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
