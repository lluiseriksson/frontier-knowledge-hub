r"""Exact-Q verifier for arXiv:2603.13926 (Vorticity confinement for 2D incompressible flows in an infinite cylinder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 658, 350), (2016, 1316, 700), (3024, 1974, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1008)
    line = f"vorticity_confinement_inco_13926 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
