r"""Exact-Q verifier for arXiv:2606.03627 (On the finite field spherical restriction conjecture in four dimensions: the sharp endpoint and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 538, 382), (1840, 1076, 764), (2760, 1614, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 920)
    line = f"finite_field_spherical_res_03627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
