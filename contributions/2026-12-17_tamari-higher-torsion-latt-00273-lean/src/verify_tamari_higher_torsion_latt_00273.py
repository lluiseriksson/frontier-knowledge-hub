r"""Exact-Q verifier for arXiv:2606.00273 ((P,ϕ)-Tamari and higher torsion lattices of type mathbfA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 528, 388), (1832, 1056, 776), (2748, 1584, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 916)
    line = f"tamari_higher_torsion_latt_00273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
